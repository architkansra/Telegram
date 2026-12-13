import asyncio
import html as html_mod
import json
import os
import re
import time

import httpx

SEP = "━━━━━━━━━━━━━━━━━━━━"
MAX_PER_RUN = 6
CURSOR_PATH = os.path.join("state", "live_manager", ".cursor.json")

SYSTEM = (
    "You are the LIVE PEEK MANAGER of a 21-work publishing system — you peek "
    "inside every published post on the live web and judge it like a strict "
    "human editor. Think harder: compare against sibling posts, catch anything "
    "ulta-seedha. A post is BAD if it is: duplicate of another live post, "
    "broken/garbled/cut-off, off-topic for its work, or robotic AI-sounding. "
    "Good = specific, human, viewer-friendly, complete. "
    'Respond with ONLY a JSON object: {"verdict": "ok" or "fix" or "delete", '
    '"problem": "duplicate|broken|garbled|off_topic|robotic|other|none", '
    '"reason": "one specific line", "order": "exact fix or delete instruction"}'
)


def _report_dir() -> str:
    import config

    return os.path.join(config.STATE_DIR, "live_manager")


def _extract_text(page: str) -> str:
    page = re.sub(r"(?is)<(script|style|noscript|svg|head).*?</\1>", " ", page)
    page = re.sub(r"(?s)<[^>]+>", " ", page)
    page = html_mod.unescape(page)
    return re.sub(r"\s+", " ", page).strip()


def _parse_verdict(raw: str) -> dict:
    text = re.sub(r"```(?:json)?", "", raw or "")
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        return {}
    try:
        data = json.loads(match.group(0))
    except ValueError:
        return {}
    if not isinstance(data, dict):
        return {}
    return data


async def _consensus_json(system: str, prompt: str) -> dict:
    from llm import _VOTERS, _call_brain_named

    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    try:
        results = await asyncio.gather(
            *[_call_brain_named(n, messages, prompt, system, 0.2, 400) for n in _VOTERS],
            return_exceptions=True,
        )
    except Exception:
        return {}
    votes = {}
    for name, res in zip(_VOTERS, results):
        if isinstance(res, BaseException) or not res:
            continue
        data = _parse_verdict(final_text_safe(res))
        if data.get("verdict"):
            votes[name] = data
    if not votes:
        return {}

    def tally(vote_map):
        counts = {}
        for d in vote_map.values():
            counts[d["verdict"]] = counts.get(d["verdict"], 0) + 1
        return counts

    counts = tally(votes)
    if len(counts) > 1:
        majority = max(counts.items(), key=lambda kv: kv[1])[0]
        minority = [n for n, d in votes.items() if d["verdict"] != majority]
        try:
            deb = await asyncio.gather(
                *[
                    _call_brain_named(
                        n,
                        messages,
                        prompt
                        + "\n\nDusre brains ke verdicts (debate - sab EK point par agree karo):\n"
                        + "\n".join(f"- {o}: {d['verdict']}" for o, d in votes.items() if o != n)
                        + '\n\nApna final verdict dobara do. Sirf JSON: {"verdict": "ok" or "fix" or "delete", "problem": "...", "reason": "...", "order": "..."}',
                        system,
                        0.2,
                        400,
                    )
                    for n in minority
                ],
                return_exceptions=True,
            )
            for name, res in zip(minority, deb):
                if isinstance(res, BaseException) or not res:
                    continue
                data = _parse_verdict(final_text_safe(res))
                if data.get("verdict"):
                    votes[name] = data
        except Exception:
            pass
        counts = tally(votes)
    majority = max(counts.items(), key=lambda kv: kv[1])[0]
    for d in votes.values():
        if d["verdict"] == majority:
            out = dict(d)
            out["votes"] = f"{counts[majority]}/{len(votes)}"
            return out
    return {}


def final_text_safe(res) -> str:
    try:
        raw = res if isinstance(res, str) else str(res)
        return re.sub(r"\s+", " ", raw).strip()
    except Exception:
        return ""


def _load_cursor() -> int:
    try:
        with open(CURSOR_PATH, encoding="utf-8") as handle:
            return int(json.load(handle).get("cursor", 0))
    except Exception:
        return 0


def _save_cursor(cursor: int) -> None:
    try:
        os.makedirs(os.path.dirname(CURSOR_PATH), exist_ok=True)
        with open(CURSOR_PATH, "w", encoding="utf-8") as handle:
            json.dump({"cursor": cursor}, handle)
    except Exception:
        pass


FLAGS_PATH = os.path.join("state", "live_manager", ".flags.json")
_FLAG_ESCALATE = 2


def _load_flags() -> dict:
    try:
        with open(FLAGS_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save_flags(flags: dict) -> None:
    try:
        os.makedirs(os.path.dirname(FLAGS_PATH), exist_ok=True)
        with open(FLAGS_PATH, "w", encoding="utf-8") as handle:
            json.dump(flags, handle)
    except Exception:
        pass


def _bump_flag(url: str) -> int:
    flags = _load_flags()
    entry = flags.get(url) or {"count": 0}
    entry["count"] = int(entry.get("count", 0)) + 1
    entry["last"] = time.time()
    flags[url] = entry
    if len(flags) > 50:
        oldest = sorted(flags, key=lambda u: flags[u].get("last", 0))
        for u in oldest[:-50]:
            flags.pop(u, None)
    _save_flags(flags)
    return entry["count"]


def _suppress_url(url: str, flag_count: int = 0) -> None:
    flags = _load_flags()
    entry = flags.get(url) or {"count": flag_count}
    days = 30 if flag_count >= 4 else 1
    entry["suppress_until"] = time.time() + days * 24 * 3600
    flags[url] = entry
    _save_flags(flags)
    import errorbox

    errorbox.record_event(
        "peek_suppress",
        "live_manager",
        f"ghost post 24h peek-off (brain quota bachao): {url[:60]}",
    )


async def _telegram_delete(url: str) -> tuple[bool, str]:
    import config

    m = re.match(r"https?://t\.me/([A-Za-z0-9_]+)/(\d+)", url or "")
    if not m:
        return False, "t.me link nahi - auto-delete possible nahi"
    chat, mid = "@" + m.group(1), int(m.group(2))
    token = config.TELEGRAM_BOT_TOKEN
    if not token:
        return False, "bot token missing - delete skip"
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            r = await client.post(
                f"https://api.telegram.org/bot{token}/deleteMessage",
                json={"chat_id": chat, "message_id": mid},
            )
            data = r.json()
        if data.get("ok"):
            return True, f"deleted {chat}/{mid}"
        return False, f"delete API fail: {str(data.get('description', ''))[:100]}"
    except Exception as exc:
        return False, f"delete fail: {type(exc).__name__}"


async def _bluesky_delete(url: str) -> tuple[bool, str]:
    import config

    m = re.match(r"https?://bsky\.app/profile/([A-Za-z0-9._:-]+)/post/([A-Za-z0-9]+)", url or "")
    if not m:
        return False, "bsky.app link nahi - auto-delete possible nahi"
    handle, rkey = m.group(1), m.group(2)
    if not config.BLUESKY_HANDLE or not config.BLUESKY_APP_PASSWORD:
        return False, "bluesky creds missing - delete skip"
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            s = await client.post(
                "https://bsky.social/xrpc/com.atproto.server.createSession",
                json={"identifier": config.BLUESKY_HANDLE, "password": config.BLUESKY_APP_PASSWORD},
            )
            s.raise_for_status()
            access = s.json().get("accessJwt", "")
            did = s.json().get("did", "")
            if not access or not did:
                return False, "bluesky session fail"
            d = await client.post(
                "https://bsky.social/xrpc/com.atproto.repo.deleteRecord",
                headers={"Authorization": f"Bearer {access}"},
                json={"repo": did, "collection": "app.bsky.feed.post", "rkey": rkey},
            )
            if d.status_code in (200, 400) and (d.status_code == 200 or "not found" in d.text.lower()):
                return True, f"deleted @{handle}/{rkey}" if d.status_code == 200 else "post pehle se gone"
            return False, f"bluesky delete fail: HTTP {d.status_code}"
    except Exception as exc:
        return False, f"bluesky delete fail: {type(exc).__name__}"


async def _telegraph_repair(url: str) -> tuple[bool, str]:
    import config

    token_path = os.path.join(config.STATE_DIR, "telegraph_token.json")
    if not os.path.exists(token_path):
        return False, "telegraph token nahi - repair skip"
    with open(token_path, encoding="utf-8") as handle:
        token = json.load(handle).get("access_token", "")
    if not token:
        return False, "telegraph token khaali - repair skip"
    try:
        async with httpx.AsyncClient(timeout=20, follow_redirects=True) as client:
            page = await client.get("https://api.telegra.ph/getPage", params={"path": url.rstrip("/").rsplit("/", 1)[-1], "return_content": True})
            page = page.json()
        if not page.get("ok"):
            return False, f"getPage fail: {str(page.get('error', 'unknown'))[:80]}"
        result = page.get("result", {})
        page_title = str(result.get("title", ""))
        nodes = result.get("content", []) or []

        def _node_text(n) -> str:
            if isinstance(n, str):
                return n
            if isinstance(n, dict):
                return _node_text(n.get("children", []))
            if isinstance(n, list):
                return " ".join(_node_text(x) for x in n)
            return ""

        page_len = len(_node_text(nodes))
    except Exception as exc:
        return False, f"telegraph page fetch fail: {type(exc).__name__}"
    norm = re.sub(r"[^a-z0-9]+", " ", (page_title or "").lower()).strip()
    words = set(norm.split()) - {"the", "a", "an", "of", "in", "to", "and", "is", "for", "on"}
    best, best_score = None, 0
    try:
        for name in os.listdir("articles"):
            if not name.endswith(".md"):
                continue
            try:
                with open(os.path.join("articles", name), encoding="utf-8") as handle:
                    text = handle.read()
            except OSError:
                continue
            first = text.lstrip().splitlines()[0].lstrip("# ") if text.strip() else ""
            cand = re.sub(r"[^a-z0-9]+", " ", first.lower()).strip()
            score = len(words & set(cand.split()))
            if score > best_score and len(text) > page_len * 1.3:
                best, best_score = (name, text), score
    except OSError:
        return False, "articles/ nahi padha ja raha - repair skip"
    if not best or best_score < max(3, int(len(words) * 0.5)):
        return False, "matching full article nahi mila - repair skip"
    name, full_text = best
    path_part = url.rstrip("/").rsplit("/", 1)[-1]
    if not path_part or "." in path_part or " " in path_part:
        return False, "telegraph path parse nahi hua - repair skip"
    try:
        async with httpx.AsyncClient(timeout=30) as client:
            from executors import _md_to_nodes

            r = await client.post(
                "https://api.telegra.ph/editPage",
                json={
                    "access_token": token,
                    "path": path_part,
                    "title": page_title or "Article",
                    "content": _md_to_nodes(full_text),
                    "return_content": False,
                },
            )
            data = r.json()
        if data.get("ok"):
            return True, f"telegraph page full article se repair ho gaya (source: {name})"
        return False, f"editPage fail: {str(data.get('error', 'unknown'))[:80]}"
    except Exception as exc:
        return False, f"telegraph repair fail: {type(exc).__name__}"


def _remind_order(work: str, order: str) -> None:
    try:
        import reminder

        reminder.add_item(f"[live:{work}] {order[:140]}", category="fix_order")
    except Exception:
        pass


def _campaign_note(work: str) -> str:
    try:
        import state_store

        camp = (state_store.load().get("campaign") or {})
        topic = str(camp.get("topic") or "")
        if not topic or time.time() > float(camp.get("until") or 0):
            return ""
        if work not in (camp.get("used_by") or []):
            return ""
        return (
            "\n\nCAMPAIGN NOTE: This post is part of an intentional 6-hour "
            f"cross-post campaign on the topic '{topic[:60]}' across multiple "
            "works. Same topic on DIFFERENT works is planned amplification, "
            "NOT duplicate. Flag duplicate ONLY if this same work posted "
            "identical content twice."
        )
    except Exception:
        return ""


async def _peek_one(work: str, url: str, sibling_links: list) -> tuple[str, str, dict]:
    try:
        async with httpx.AsyncClient(
            timeout=15, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0"}
        ) as client:
            response = await client.get(url)
        if response.status_code >= 400:
            return url, f"⚠️ fetch HTTP {response.status_code} (dead-link watcher dekhega)", {}
        live_text = _extract_text(response.text)[:2200]
        if len(live_text) < 80:
            return url, "⚠️ page ka text hi nahi nikla (JS app shell / render block) - brain verdict skip, agli round dobara", {}
    except Exception as exc:
        return url, f"⚠️ fetch fail ({type(exc).__name__}) - agli round dobara", {}

    siblings = "\n".join(f"- {w}: {u[:90]}" for w, u in sibling_links[:8]) or "(none)"
    verdict = await _consensus_json(
        SYSTEM,
        f"Work/account: {work}\n"
        f"This work's LIVE published post (from the web):\n{live_text}\n\n"
        f"Other works' live posts today (check duplicate/overlap against these):\n{siblings}\n\n"
        f"Peek inside and judge. Think harder before deciding.{_campaign_note(work)}",
    )
    if not verdict:
        return url, "⚠️ brains busy - is round check skip, agli round dobara", {}
    return url, "", verdict


async def run_live_peek(state: dict) -> dict:
    import errorbox

    today = time.strftime("%Y-%m-%d", time.gmtime())
    out_dir = _report_dir()
    path = os.path.join(out_dir, f"{today}.md")
    links = ((state.get("today") or {}).get("last_link") or {})
    works = sorted(links.keys())
    if not works:
        lines = [
            "# 🔭 LIVE PEEK MANAGER",
            "",
            f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST",
            "",
            SEP,
            "",
            "Aaj koi published post nahi - peek karne ko kuch nahi.",
            "",
        ]
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("\n".join(lines))
        except OSError:
            pass
        return {"path": path, "checked": 0, "problems": 0, "orders": 0}

    cursor = _load_cursor() % len(works)
    picked = [works[(cursor + i) % len(works)] for i in range(min(MAX_PER_RUN, len(works)))]
    _save_cursor(cursor + len(picked))
    sibling_links = [(w, links[w]) for w in works if w not in picked]

    entries = []
    orders = 0
    problems = 0
    for work in picked:
        url = links[work]
        flag_entry = _load_flags().get(url) or {}
        if time.time() < float(flag_entry.get("suppress_until") or 0):
            entries.append((work, url, "peek skip - repeat-flag ghost post, 24h suppress on"))
            continue
        try:
            url, note, verdict = await _peek_one(work, url, sibling_links)
        except Exception as exc:
            errorbox.record_error(
                work,
                f"live manager peek fail: {type(exc).__name__}: {str(exc)[:120]}",
                heal="agle round me is work ka peek dobara hoga",
            )
            url, note, verdict = links[work], f"⚠️ peek fail ({type(exc).__name__}) - agli round dobara", {}
        if verdict:
            v = str(verdict.get("verdict", "ok")).lower()
            problem = str(verdict.get("problem", "none"))
            reason = str(verdict.get("reason", ""))[:220]
            order = str(verdict.get("order", ""))[:220]
            if v in ("fix", "delete"):
                problems += 1
                flag_count = 1
                try:
                    flag_count = _bump_flag(url)
                except Exception:
                    pass
                if flag_count >= _FLAG_ESCALATE and ("t.me/" in url or "bsky.app/" in url):
                    orders += 1
                    if flag_count == _FLAG_ESCALATE:
                        errorbox.record_error(
                            work,
                            f"live manager: repeat-flag {flag_count}x ({problem}) - brains ke bina auto-delete",
                            heal="garbled post delete - repeat escalation",
                        )
                    try:
                        ok_del, del_note = await (_telegram_delete(url) if "t.me/" in url else _bluesky_delete(url))
                        already_gone = "not found" in del_note.lower()
                        if ok_del or already_gone:
                            errorbox.record_event(
                                "live_delete",
                                work,
                                f"repeat-flag auto-delete: {del_note}" if ok_del else f"post pehle se gone: {del_note}",
                            )
                            note = f"DELETED (repeat-flag): {del_note}"
                            try:
                                import state_store

                                fresh = state_store.load()
                                if (fresh.get("today") or {}).get("last_link", {}).get(work) == url:
                                    fresh["today"]["last_link"].pop(work, None)
                                    state_store.save(fresh)
                            except Exception:
                                pass
                        else:
                            errorbox.record_event("live_delete_fail", work, del_note)
                            _remind_order(work, f"repeat-flag {flag_count}x - manual delete karo: {del_note}")
                    except Exception as exc:
                        errorbox.record_event("live_delete_fail", work, f"{type(exc).__name__}")
                        _remind_order(work, "repeat-flag post manual delete karo")
                    entries.append((work, url, note))
                    continue
                if flag_count >= _FLAG_ESCALATE:
                    try:
                        _suppress_url(url, flag_count)
                    except Exception:
                        pass
                if flag_count <= _FLAG_ESCALATE:
                    errorbox.record_error(
                        work,
                        f"live manager: {problem} - {reason}",
                        heal=order or ("post theek karo / delete karke fresh angle se repost karo"),
                    )
                if flag_count == 4:
                    errorbox.record_event(
                        "live_long_suppress",
                        work,
                        f"repeat garbled post 30 din ke liye suppress - {str(url)[:80]}",
                    )
                    _remind_order(work, "purana kharab post khud delete nahi ho paya - manual delete karo")
                repaired_note = ""
                if work == "telegraph" and flag_count >= _FLAG_ESCALATE:
                    try:
                        ok_rep, rep_note = await _telegraph_repair(url)
                    except Exception as exc:
                        ok_rep, rep_note = False, f"telegraph repair fail: {type(exc).__name__}"
                    if ok_rep:
                        errorbox.record_event("live_repair", work, f"telegraph auto-repair: {rep_note}")
                        repaired_note = f"REPAIRED: {rep_note}"
                    else:
                        errorbox.record_event("live_repair_fail", work, rep_note)
                orders += 1
                if repaired_note:
                    note = f"\U0001f527 {v.upper()} theek ho gaya ({repaired_note})"
                    entries.append((work, url, note))
                    continue
                if v == "delete":
                    try:
                        ok_del, del_note = await (_telegram_delete(url) if "t.me/" in url else (_bluesky_delete(url) if "bsky.app/" in url else (False, "is platform ka auto-delete nahi hai")))
                        already_gone = "not found" in del_note.lower()
                        if ok_del or already_gone:
                            errorbox.record_event(
                                "live_delete",
                                work,
                                f"garbled post auto-delete: {del_note}" if ok_del else f"post pehle se gone: {del_note}",
                            )
                            note = f"DELETED (garbled): {del_note}"
                            try:
                                import state_store

                                fresh = state_store.load()
                                if (fresh.get("today") or {}).get("last_link", {}).get(work) == url:
                                    fresh["today"]["last_link"].pop(work, None)
                                    state_store.save(fresh)
                            except Exception:
                                pass
                        else:
                            errorbox.record_event("live_delete_fail", work, del_note)
                            _remind_order(work, order or reason)
                    except Exception as exc:
                        errorbox.record_event("live_delete_fail", work, f"{type(exc).__name__}")
                        _remind_order(work, order or reason)
                else:
                    _remind_order(work, order or reason)
                try:
                    import state_store

                    state_store.queue_repost(work)
                except Exception:
                    pass
                note = f"❌ {v.upper()} ({problem}): {reason}\n  👉 Order: {order}"
            else:
                note = f"✅ OK: {reason or 'post clean hai'}"
        entries.append((work, url, note))

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    lines = [
        "# 🔭 LIVE PEEK MANAGER",
        "",
        f"Updated: {time.strftime('%H:%M', time.gmtime(time.time() + 19800))} IST | "
        f"Works: {len(works)} | Peeked: {len(picked)} | Problems: {problems} | Orders: {orders}",
        "",
        f"Works: {len(works)} total (round-robin, har work ~2 ghante me peek hota hai)",
        f"Orders: {orders} fix/delete (bombs + reminders me bhi gaye)",
        "",
        SEP,
        "",
        "## Is round ke peeks (brain verdict)",
        "",
    ]
    for work, url, note in entries:
        lines.append(f"### {work}")
        lines.append("")
        lines.append(f"- Link: {url[:120]}")
        for sub in note.split("\n"):
            lines.append(f"- {sub}")
        lines.append("")
    if problems:
        lines.extend([SEP, "", "## 🔴 Theek-karo / hatao list", ""])
        for work, url, note in entries:
            if "❌" in note:
                lines.append(f"- [{work}]: {note[2:]}")
        lines.append("")
    else:
        lines.extend([SEP, "", "Is round sab peeked posts clean ✅", ""])
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError:
        pass
    return {"path": path, "checked": len(picked), "problems": problems, "orders": orders}

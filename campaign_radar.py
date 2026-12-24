"""CAMPAIGN RADAR — Part B (multi-site clipping-campaign scanner).

Part A (cr_radar.py) = Content Rewards ka engine.
Part B (ye file) = saare sites ke campaigns ek jagah, rules + video-sources
auto-record, aur Telegram pe ek neat digest (gaps ke saath, spam nahi).

Site adapters ek pattern follow karte hain: har adapter fetch+parse karke
normalized dicts deta hai. Jis site ka public data nahi hai (jaise Whop),
wo baad me reverse-api-engineer capture se client ban ke isi registry me
jud jayega — bina is file ke structure chhede.
"""

import json
import os
import re
from datetime import datetime, timezone

import cr_radar

import config
import campaign_compliance

STATE_DIR = os.path.join(config.STATE_DIR, "campaign_radar")
RULES_DIR = os.path.join(STATE_DIR, "rules")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
JOINED_PATH = os.path.join(STATE_DIR, "joined.jsonl")
CLIP_CHAT_PATH = os.path.join(config.STATE_DIR, "clip_chat.json")
BANNER = "🎬🎬🎬 CLIP FACTORY 🎬🎬🎬"
DIGEST_MAX = 5
DIGEST_COOLDOWN_MIN = 180
MIN_SEND_SCORE = float(os.getenv("CAMPAIGN_MIN_SCORE", "4.0"))
MAX_SEND_SCORE = 10.0

CR_JOIN = "https://contentrewards.com/c/campaigns/{}"


def _norm_cr(camp: dict) -> dict:
    cid = str(camp.get("id") or camp.get("brand") or "")
    platforms = camp.get("platforms") or []
    plats = [p if isinstance(p, str) else str(p.get("name", "")) for p in platforms]
    desc = str(camp.get("description") or "")
    sources = re.findall(r"https?://[^\s|)\]]+", desc)
    return {
        "site": "content_rewards",
        "id": cid,
        "brand": (camp.get("brand") or "?"),
        "title": str(camp.get("title") or "").replace("$$", "$"),
        "budget_left": camp.get("availableBudgetRaw") or 0,
        "budget_total": camp.get("budgetTotalRaw") or 0,
        "rate": (camp.get("ratePer1kLabel") or "").lstrip("$") or "?",
        "platforms": plats,
        "category": camp.get("category") or "",
        "creators": camp.get("creatorCountRaw") or 0,
        "join_url": CR_JOIN.format(cid),
        "rules": desc,
        "sources": sources,
        "needs_application": bool(camp.get("requiresApplication")),
    }


async def _fetch_content_rewards() -> tuple[list[dict], str]:
    import httpx

    async with httpx.AsyncClient(timeout=cr_radar.TIMEOUT, follow_redirects=True, headers={"User-Agent": cr_radar.UA}) as client:
        response = await client.get(cr_radar.CAMPAIGNS_URL)
    if response.status_code != 200:
        return [], f"non-200 ({response.status_code})"
    camps = [c for c in cr_radar._parse_campaigns(response.text) if c.get("id")]
    return [_norm_cr(c) for c in camps], ""


ADAPTERS = {
    "content_rewards": _fetch_content_rewards,
}


def _safe_name(cid: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", cid)[:80]


def _save_rules_file(camp: dict) -> str:
    try:
        os.makedirs(RULES_DIR, exist_ok=True)
        path = os.path.join(RULES_DIR, f"{_safe_name(camp['id'])}.md")
        plats = ", ".join(camp["platforms"]) or "?"
        srcs = "\n".join(f"- {s}" for s in camp["sources"]) or "- (description me link nahi)"
        body = (
            f"# {camp['brand']} — {camp['title']}\n\n"
            f"- Site: {camp['site']}\n"
            f"- Join: {camp['join_url']}\n"
            f"- Rate: {camp['rate']} / 1k views\n"
            f"- Budget: ${camp['budget_left']:,.0f} bacha / ${camp['budget_total']:,.0f} total\n"
            f"- Platforms: {plats}\n"
            f"- Category: {camp['category']} | Creators: {camp['creators']}\n"
            f"- Application required: {'haan' if camp['needs_application'] else 'nahi'}\n"
            f"- Recorded: {datetime.now(timezone.utc).isoformat()}\n\n"
            f"## Video sources (description se)\n{srcs}\n\n"
            f"## Rules (campaign description)\n{camp.get('rules') or '(khaali)'}\n\n"
            f"## Compliance checklist\n{campaign_compliance.checklist(camp)}\n"
        )
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(body)
        return path
    except OSError:
        return ""


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save_state(state: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(STATE_PATH, "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass


async def instant_commit() -> int:
    """R275: radar state run ke dauran hi GitHub pe commit — 55-min cancel se bachao.

    Pehle ye state run ke END wale 'Commit state' step par depend karti thi,
    par python step 55-min pe cancel hota hai to wo step kabhi nahi chalta —
    isliye joined.jsonl / state.json / rules kabhi repo me pahunchi hi nahi.
    """
    try:
        import hashlib
        import json

        import executors

        files = {STATE_PATH: ""}
        if os.path.exists(JOINED_PATH):
            files[JOINED_PATH] = ""
        if os.path.exists(CLIP_CHAT_PATH):
            files[CLIP_CHAT_PATH] = ""
        for name in os.listdir(RULES_DIR) if os.path.isdir(RULES_DIR) else []:
            path = os.path.join(RULES_DIR, name)
            if os.path.isfile(path):
                files[path] = ""
        cache_path = os.path.join(config.STATE_DIR, "campaign_radar_commit_cache.json")
        try:
            with open(cache_path, encoding="utf-8") as handle:
                cache = json.load(handle)
        except (OSError, ValueError):
            cache = {}
        committed = 0
        for path in files:
            try:
                with open(path, encoding="utf-8") as handle:
                    content = handle.read()
                rel = os.path.relpath(path, os.path.dirname(config.STATE_DIR)).replace(os.sep, "/")
                digest = hashlib.sha256(content.encode()).hexdigest()
                if cache.get(rel) == digest:
                    continue
                force = os.path.abspath(path) == os.path.abspath(JOINED_PATH)
                kwargs = {"force": True} if force else {}
                if await executors.commit_site_file(rel, content, **kwargs):
                    cache[rel] = digest
                    committed += 1
            except Exception:
                continue
        try:
            os.makedirs(config.STATE_DIR, exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as handle:
                json.dump(cache, handle)
        except OSError:
            pass
        return committed
    except Exception:
        return 0


async def commit_joined() -> bool:
    try:
        import hashlib

        import executors

        with open(JOINED_PATH, encoding="utf-8") as handle:
            content = handle.read()
        rel = os.path.relpath(JOINED_PATH, os.path.dirname(config.STATE_DIR)).replace(os.sep, "/")
        committed = await executors.commit_site_file(rel, content, force=True)
        if committed:
            cache_path = os.path.join(config.STATE_DIR, "campaign_radar_commit_cache.json")
            try:
                with open(cache_path, encoding="utf-8") as handle:
                    cache = json.load(handle)
                if not isinstance(cache, dict):
                    cache = {}
            except (OSError, ValueError):
                cache = {}
            cache[rel] = hashlib.sha256(content.encode()).hexdigest()
            try:
                os.makedirs(config.STATE_DIR, exist_ok=True)
                with open(cache_path, "w", encoding="utf-8") as handle:
                    json.dump(cache, handle)
            except OSError:
                pass
        return committed
    except Exception:
        return False


def get_clip_chat() -> int | None:
    try:
        with open(CLIP_CHAT_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        return int(data.get("chat_id")) if data.get("chat_id") else None
    except Exception:
        return None


def set_clip_chat(chat_id: int, title: str = "") -> None:
    try:
        os.makedirs(os.path.dirname(CLIP_CHAT_PATH), exist_ok=True)
        with open(CLIP_CHAT_PATH, "w", encoding="utf-8") as handle:
            json.dump({"chat_id": int(chat_id), "title": title, "ts": datetime.now(timezone.utc).isoformat()}, handle)
    except OSError:
        pass


def _rate_value(camp: dict) -> float | None:
    raw = str(camp.get("rate") or "").lstrip("$").strip()
    match = re.search(r"\d+(?:\.\d+)?", raw)
    if not match:
        return None
    try:
        return float(match.group())
    except ValueError:
        return None


def _score_value(camp: dict) -> float:
    sc = camp.get("_score") or {}
    raw = sc.get("score") if isinstance(sc, dict) else None
    if raw is None:
        raw = camp.get("score", 0)
    try:
        return float(raw or 0)
    except (TypeError, ValueError):
        return 0.0


def score_campaign(camp: dict) -> dict:
    """GOLDEN RULES scorer — rate, minimum-risk, budget, competition, platforms, sources.

    Industry research (2026): avg $1/1k, good $2+/1k; $2k-10k budget best zone;
    needs_application = friction; creators count = competition; sources = content milega.
    """
    score = 0.0
    reasons = []
    rate = _rate_value(camp)
    if rate is None or rate <= 0:
        reasons.append("rate ?")
    elif rate >= 4.0:
        score += 3.0
        reasons.append(f"premium rate ${rate}/1k")
    elif rate >= 2.0:
        score += 2.5
        reasons.append(f"achha rate ${rate}/1k")
    elif rate >= 1.0:
        score += 1.5
        reasons.append(f"avg rate ${rate}/1k")
    else:
        score += 0.5
        reasons.append(f"low rate ${rate}/1k")
    budget = camp.get("budget_left") or 0
    if budget >= 10000:
        score += 2.5
        reasons.append(f"solid budget ${budget:,.0f}")
    elif budget >= 2000:
        score += 2.0
        reasons.append(f"budget ${budget:,.0f} (2k-10k zone)")
    elif budget >= 500:
        score += 1.0
        reasons.append(f"chhota budget ${budget:,.0f}")
    else:
        reasons.append(f"budget sirf ${budget:,.0f}")
    if camp.get("needs_application"):
        score -= 1.5
        reasons.append("application chahiye")
    try:
        creators = int(camp.get("creators") or 0)
    except Exception:
        creators = 0
    if creators >= 500:
        score -= 1.0
        reasons.append(f"crowded ({creators} clippers)")
    elif creators >= 200:
        score -= 0.5
        reasons.append(f"competition medium ({creators})")
    elif creators:
        score += 0.5
        reasons.append(f"kam competition ({creators})")
    plats = [p.lower() for p in camp.get("platforms") or []]
    if not plats:
        score += 0.5
        reasons.append("platforms open")
    elif {"instagram", "youtube"} & set(plats):
        score += 1.0
        reasons.append("IG/YT allowed")
    if camp.get("sources"):
        score += 0.5
        reasons.append("source content hai")
    else:
        reasons.append("sources nahi mile")
    score = max(0.0, min(10.0, score))
    if score >= 7.0:
        verdict = "🟢 JOIN KARO"
    elif score >= 5.0:
        verdict = "🟡 TRY KARO"
    elif score >= 3.0:
        verdict = "🟠 WEAK"
    else:
        verdict = "🔴 SKIP"
    return {"score": round(score, 1), "verdict": verdict, "reasons": reasons}


def _digest(camps: list[dict], extra: int) -> str:
    parts = [BANNER, "", f"🎯 CAMPAIGN RADAR — {len(camps)} eligible campaign{'s' if len(camps) != 1 else ''} mile", ""]
    for n, c in enumerate(camps, 1):
        plats = ", ".join(c["platforms"]) or "?"
        sc = c.get("_score") or {}
        parts.append(f"{n}) {c['brand']}" + (f" — {c['title']}" if c["title"] else ""))
        parts.append(f"   💰 ${c['budget_left']:,.0f} bacha · {c['rate']}/1k · {plats}")
        if sc:
            parts.append(f"   {sc.get('verdict', '')} SCORE {sc.get('score') or 0}/10 — {', '.join(sc.get('reasons', [])[:4])}")
        parts.append(f"   🔗 {c['join_url']}")
        if c["sources"]:
            parts.append(f"   🎬 {c['sources'][0]}")
        parts.append("")
    if extra:
        parts.append(f"+ {extra} aur bache — contentrewards.com/campaigns pe dekho")
        parts.append("")
    parts.append("Pehle link kholo aur site pe JOIN karo — phir wapas aake ✅ dabao, clips banana shuru.")
    return "\n".join(parts)


def _keyboard(camps: list[dict]):
    try:
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    except ImportError:
        return None
    rows = []
    for c in camps:
        sc = c.get("_score") or {}
        label = f"{sc.get('score', '?')}/10 · {c['brand'][:16]}"
        rows.append([
            InlineKeyboardButton(f"✅ {label}", callback_data=f"crjoin:{c['id']}"),
            InlineKeyboardButton("➖", callback_data=f"crskip:{c['id']}"),
        ])
    return refresh_keyboard(InlineKeyboardMarkup(rows))


def _append_joined(entry: dict) -> bool:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(JOINED_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
        return True
    except OSError:
        return False


def joined_campaigns() -> list[dict]:
    try:
        with open(JOINED_PATH, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except OSError:
        return []


def _campaign_button_label(text: str) -> str:
    label = text
    for prefix in ("✅ ", "⚠️ "):
        if label.startswith(prefix):
            label = label[len(prefix):]
            break
    if label.endswith(" — retry"):
        label = label[:-len(" — retry")]
    if label.startswith("JOINED · "):
        label = label[len("JOINED · "):]
    return label


def refresh_keyboard(markup, retry_ids=None):
    if markup is None:
        return None
    try:
        from telegram import InlineKeyboardButton, InlineKeyboardMarkup
    except ImportError:
        return markup
    joined_ids = {str(entry.get("id")) for entry in joined_campaigns() if entry.get("id")}
    retry_ids = {str(cid) for cid in (retry_ids or set())}
    rows = []
    for row in markup.inline_keyboard:
        updated_row = []
        for button in row:
            callback_data = getattr(button, "callback_data", None) or ""
            if callback_data.startswith("crjoin:"):
                cid = callback_data.split(":", 1)[1]
                if cid in joined_ids:
                    label = _campaign_button_label(button.text)
                    if cid in retry_ids:
                        updated_row.append(
                            InlineKeyboardButton(f"⚠️ JOINED · {label} — retry", callback_data=callback_data)
                        )
                    else:
                        updated_row.append(InlineKeyboardButton(f"✅ JOINED · {label}"))
                    continue
            updated_row.append(button)
        rows.append(updated_row)
    return InlineKeyboardMarkup(rows) if rows else None


def eligible_joined_campaigns() -> list[dict]:
    return [camp for camp in joined_campaigns() if _eligible(camp)]


def handle_button(cid: str, joined: bool) -> str:
    state = _load_state()
    camp = (state.get("recent") or {}).get(cid)
    if not camp:
        return "❌ Ye campaign abhi list me nahi hai — naya digest aane pe wahi dabao"
    if joined and not _eligible(camp):
        return "❌ Is campaign ke rules match nahi karte — sirf 1000 views payment + score 4–10 wale campaigns join ho sakte hain"
    if joined:
        conflicts = campaign_compliance.assessment(camp)["conflicts"]
        if conflicts:
            return "❌ " + " | ".join(conflicts)
        seen_joined = {j.get("id") for j in joined_campaigns()}
        if cid not in seen_joined:
            appended = _append_joined({
                "id": cid,
                "ts": datetime.now(timezone.utc).isoformat(),
                "status": "joined",
                **camp,
            })
            if not appended:
                return "❌ JOINED save fail — local state likhna fail hua; dobara dabao"
            _record(f"JOINED: {camp['brand']} — clip pipeline target ban gaya")
        return (
            f"✅ JOINED: {camp['brand']} — {camp['title']}\n\n"
            f"🎬 Bot ab isi campaign ke source videos se clips banayega\n"
            f"aur IG/YT pe post karega. Tera kaam khatam.\n\n"
            f"🔗 {camp['join_url']} — ye link jab submit karna ho tab kaam aayega\n"
            f"(CR pe clips submit karna ek baar manual hota hai).\n\n"
            f"⚠️ Auto-post ke liye 2 tokens (ek baar):\n"
            f"1. YouTube OAuth token\n2. Instagram Business token\n"
            f"Jab tak wo nahi — bot clips draft-ready queue me rakhega."
        )
    skipped = state.get("skipped") or {}
    skipped[cid] = datetime.now(timezone.utc).isoformat()
    state["skipped"] = skipped
    _save_state(state)
    return f"➖ Skip: {camp['brand']} — agli baar nahi bhejunga"


async def handle_button_with_commit(cid: str, joined: bool) -> tuple[str, bool]:
    reply = handle_button(cid, joined)
    if not joined or not reply.startswith("✅ JOINED:"):
        return reply, True
    try:
        committed = await commit_joined()
    except Exception:
        committed = False
    if committed:
        return reply, True
    return (
        "❌ JOINED save fail — state repo me save nahi hua. "
        "Dobara ✅ dabao; clip pipeline tab tak target nahi banega.",
        False,
    )


def _eligible(camp: dict) -> bool:
    rate = _rate_value(camp)
    score = _score_value(camp)
    return rate is not None and rate > 0 and MIN_SEND_SCORE <= score <= MAX_SEND_SCORE


def _delivery_note(chat: int, kind: str, n: int) -> None:
    try:
        import json as _json

        path = os.path.join(config.STATE_DIR, "messages.jsonl")
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(
                _json.dumps(
                    {
                        "type": "digest_sent",
                        "id": "campaign_radar",
                        "work": "digest",
                        "detail": f"{kind} → chat {chat}: {n} campaigns",
                        "ts": datetime.now(timezone.utc).isoformat(),
                    }
                )
                + "\n"
            )
    except Exception:
        pass


def _record(note: str, error: bool = False) -> None:
    try:
        import errorbox

        if error:
            errorbox.record_error("campaign_radar", note, heal="agle run me dobara try hoga")
        else:
            errorbox.record_event("campaign_radar", "digest", note)
    except Exception:
        pass


async def run_once(bot=None, chat_id: int | None = None, force: bool = False) -> dict:
    state = _load_state()
    seen = state.get("seen") or {}
    last_digest = state.get("last_digest_ts") or ""
    all_new: list[dict] = []
    fetched: list[dict] = []
    site_status = {}
    for name, adapter in ADAPTERS.items():
        try:
            camps, err = await adapter()
        except Exception as exc:
            camps, err = [], f"{type(exc).__name__}: {str(exc)[:80]}"
        if err:
            site_status[name] = f"skip ({err})"
            _record(f"{name}: {err}", error=True)
            continue
        site_status[name] = f"{len(camps)} campaigns"
        fetched.extend(camps)
        for camp in camps:
            if camp["id"] in seen:
                continue
            all_new.append(camp)
            seen[camp["id"]] = {
                "brand": camp["brand"],
                "budget": camp["budget_left"],
                "ts": datetime.now(timezone.utc).isoformat(),
            }
    all_new.sort(key=lambda c: c.get("budget_left") or 0, reverse=True)
    for camp in all_new:
        _save_rules_file(camp)
    for camp in fetched:
        camp["_score"] = score_campaign(camp)
    skipped_ids = set((state.get("skipped") or {}).keys())
    eligible = [c for c in fetched if c["id"] not in skipped_ids and _eligible(c)]
    eligible.sort(key=lambda c: (c["_score"].get("score") or 0, c.get("budget_left") or 0), reverse=True)
    recent = state.get("recent") or {}
    for camp in fetched:
        recent[camp["id"]] = {
            "brand": camp["brand"],
            "title": camp["title"],
            "rate": camp["rate"],
            "budget_left": camp["budget_left"],
            "join_url": camp["join_url"],
            "sources": camp["sources"][:3],
            "rules": camp.get("rules", ""),
            "platforms": camp.get("platforms") or [],
            "needs_application": camp.get("needs_application", False),
            "score": camp["_score"]["score"],
            "verdict": camp["_score"]["verdict"],
        }
    state["recent"] = dict(sorted(recent.items(), key=lambda kv: kv[1].get("budget_left") or 0, reverse=True))
    sent = 0
    clip_chat = get_clip_chat()
    router_chat = None
    try:
        import router as router_mod

        route = router_mod.get_route("clips")
        router_chat = int(route) if route else None
    except Exception:
        router_chat = None
    target_chat = clip_chat or router_chat or chat_id
    if eligible and bot is not None and target_chat:
        cooldown_ok = True
        if last_digest and not force:
            try:
                age_min = (datetime.now(timezone.utc) - datetime.fromisoformat(last_digest)).total_seconds() / 60
                cooldown_ok = age_min >= DIGEST_COOLDOWN_MIN
            except Exception:
                cooldown_ok = True
        if cooldown_ok:
            for start in range(0, len(eligible), DIGEST_MAX):
                batch = eligible[start:start + DIGEST_MAX]
                digest = _digest(batch, 0)
                keyboard = _keyboard(batch)
                try:
                    await bot.send_message(chat_id=target_chat, text=digest, reply_markup=keyboard)
                    sent += len(batch)
                    _delivery_note(target_chat, "DIGEST", len(batch))
                except Exception as exc:
                    _record(f"digest send fail ({target_chat}): {type(exc).__name__}: {str(exc)[:80]}", error=True)
                    try:
                        import router as router_mod

                        router_mod.send_lane("clips", digest[:4000], fallback_chat=os.environ.get("CHAT_ID", ""))
                        sent += len(batch)
                        _delivery_note(target_chat, "DIGEST-FALLBACK-DM", len(batch))
                        _record(f"digest fallback lane se bheja ({len(batch)} campaigns)")
                    except Exception as exc2:
                        _record(f"fallback bhi fail: {type(exc2).__name__}: {str(exc2)[:80]}", error=True)
            if sent:
                state["last_digest_ts"] = datetime.now(timezone.utc).isoformat()
                _record(f"digest bheja → chat {target_chat}: {sent} campaigns")
    state["seen"] = seen
    state["last_run"] = datetime.now(timezone.utc).isoformat()
    state["last_new"] = len(all_new)
    state["sites"] = site_status
    _save_state(state)
    await instant_commit()
    return {
        "new": len(all_new),
        "eligible": len(eligible),
        "digest_sent": sent,
        "sites": site_status,
        "top": [f"{c['brand']} — ${c['budget_left']:,.0f} @ {c['rate']}/1k" for c in all_new[:3]],
    }

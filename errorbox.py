import calendar
import datetime
import json
import logging
import os
import time

_BRAIN_LAST = {}


def record_brain_fail(name: str, detail: str) -> None:
    now = time.time()
    if now - _BRAIN_LAST.get(name, 0) < 600:
        return
    _BRAIN_LAST[name] = now
    record_error("brain", f"{name}: {detail}")


KNOWN_EXPIRIES = {
    "PINTEREST_TOKEN": "2026-12-10T18:34:00Z",
}


def _parse_utc(ts: str) -> float:
    return calendar.timegm(time.strptime(ts, "%Y-%m-%dT%H:%M:%SZ"))


def check_expiries(state: dict) -> None:
    expiries = dict(KNOWN_EXPIRIES)
    expiries.update(state.get("key_expiry", {}))
    now = time.time()
    for key, ts in expiries.items():
        left = _parse_utc(ts) - now
        if left < 0:
            record_error("expiry", f"{key} EXPIRED ({ts}) - re-auth karo warna kaam ruk jayega", heal="naya token banao")
        elif left < 48 * 3600:
            record_error("expiry", f"{key} {int(left // 3600)}h me expire hoga ({ts})", heal="naya token banao")


async def check_links(links) -> None:
    import asyncio
    import httpx

    async def one(url: str) -> None:
        try:
            async with httpx.AsyncClient(
                timeout=10, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0"}
            ) as client:
                response = await client.get(url)
                if response.status_code >= 400:
                    record_error("dead_link", f"{url}: HTTP {response.status_code}")
        except Exception as exc:
            record_error("dead_link", f"{url}: {type(exc).__name__}")

    await asyncio.gather(*(one(u) for u in list(links)[:5]))


_AUTH_WALL_PREFIXES = (
    "https://x.com",
    "https://twitter.com",
    "https://t.me",
    "https://telegram.me",
    "https://www.instagram.com",
    "https://facebook.com",
    "https://www.facebook.com",
)


def _strip_html(html: str) -> str:
    import re as re_mod

    text = re_mod.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html or "", flags=re_mod.S | re_mod.I)
    text = re_mod.sub(r"<[^>]+>", " ", text)
    return re_mod.sub(r"\s+", " ", text).strip()


_PLATFORM_DOMAINS = {
    "x": ("x.com", "twitter.com"),
    "devto": ("dev.to",),
    "wordpress": ("wordpress.com",),
    "bluesky": ("bsky.app",),
    "tumblr": ("tumblr.com",),
    "pinterest": ("pinterest.com", "pin.it"),
    "medium": ("medium.com",),
    "reddit": ("reddit.com",),
    "telegram_channel": ("t.me", "telegram.me"),
    "telegraph": ("telegra.ph",),
    "stars_paid_media": ("t.me", "telegram.me"),
    "star_subscriptions": ("t.me", "telegram.me"),
    "gumroad": ("gumroad.com",),
    "itchio": ("itch.io",),
    "printify": ("printify",),
    "apify": ("apify.com",),
    "rapidapi": ("rapidapi.com",),
    "buttondown": ("buttondown.com", "buttondown.email"),
    "article": ("github.com",),
    "github_sponsors": ("github.com",),
    "mini_app": ("github.io", "github.com"),
}


def verify_platform_links(work: str, links) -> None:
    from urllib.parse import urlparse

    if work == "hashnode":
        import config

        host = (getattr(config, "HASHNODE_HOST", "") or "").lower()
        domains = ("hashnode.dev", "hashnode.com", host) if host else ("hashnode",)
    else:
        domains = _PLATFORM_DOMAINS.get(work, ())
    if not domains:
        return
    for url in list(links)[:3]:
        parsed = urlparse(url)
        page = f"{parsed.netloc.lower()}{parsed.path.lower()}"
        if any(d and d in page for d in domains):
            record_event("platform_ok", work, url[:100])
        else:
            record_error(
                "wrong_platform",
                f"{work}: link {url[:90]} is platform ({domains[0]}) ka nahi lag raha - temp/wrong page?",
                heal="platform link verify karo",
            )


async def verify_link_content(links, expected_text: str) -> None:
    import asyncio
    import httpx
    import re

    keywords = [
        w
        for w in re.sub(r"[^a-z0-9 ]", " ", (expected_text or "").lower()).split()
        if len(w) > 5
    ][:8]

    async def one(url: str) -> None:
        low = url.lower()
        auth_wall = any(low.startswith(p) for p in _AUTH_WALL_PREFIXES)
        try:
            async with httpx.AsyncClient(
                timeout=15, follow_redirects=True, headers={"User-Agent": "Mozilla/5.0"}
            ) as client:
                response = await client.get(url)
            if response.status_code >= 400:
                record_error("dead_link", f"{url}: HTTP {response.status_code}")
                return
            if auth_wall:
                record_event("link_content_ok", "publish", f"{url} (auth-wall, status-only ok)")
                return
            text = _strip_html(response.text).lower()
            if len(text) < 200:
                record_error("link_empty", f"{url}: page khali/near-empty ({len(text)} chars)")
                return
            hits = 0
            if keywords:
                hits = sum(1 for k in keywords if k in text)
                if hits == 0:
                    record_error(
                        "link_no_content",
                        f"{url}: page live hai par hamara content nahi mila ({len(text)} chars)",
                    )
                    return
            record_event(
                "link_content_ok",
                "publish",
                f"{url} ({hits}/{len(keywords) if keywords else 'n/a'} keywords, {len(text)} chars)",
            )
        except Exception as exc:
            record_error("dead_link", f"{url}: {type(exc).__name__}")

    await asyncio.gather(*(one(u) for u in list(links)[:3]))

STATE_DIR = os.path.join("state")
ERRORS_PATH = os.path.join(STATE_DIR, "errors.jsonl")
MESSAGES_PATH = os.path.join(STATE_DIR, "messages.jsonl")
MAX_LINES = 400

DIAGNOSES = [
    ("401", "auth token expired/invalid - token refresh ya re-auth chahiye"),
    ("403", "permission denied - bot ko admin/role chahiye"),
    ("429", "rate limit ya quota - agle run me auto-retry hoga"),
    ("key missing", "secret missing - GitHub secrets me add karo"),
    ("chat not found", "chat id/username galat hai ya user ne bot /start nahi kiya"),
    ("not a member", "bot ko channel admin banao (Post Messages ON)"),
    ("readtimeout", "network timeout - agle run me auto-retry hoga"),
    ("connecterror", "network unreachable - agle run me auto-retry hoga"),
    ("exceeded your current quota", "AI brain quota khatam - agli brain pe fallback ho gaya"),
    ("unsupported", "platform ne request reject ki - content format check karo"),
]


def _append(path: str, entry: dict) -> None:
    entry = dict(entry, ts=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        if path == ERRORS_PATH and _recent_duplicate(entry):
            return
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
        _trim(path)
    except Exception as exc:
        logging.warning("errorbox append fail (%s): %s", path, exc)


def _recent_duplicate(entry: dict, window_hours: int = 12) -> bool:
    try:
        with open(ERRORS_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
    except Exception:
        return False
    cutoff = time.time() - window_hours * 3600
    for line in lines[-50:]:
        try:
            old = json.loads(line)
        except ValueError:
            continue
        if (
            old.get("work") == entry.get("work")
            and old.get("detail") == entry.get("detail")
            and old.get("ts", "") >= time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(cutoff))
        ):
            return True
    return False


def _trim(path: str) -> None:
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.readlines()
        if len(lines) > MAX_LINES:
            with open(path, "w", encoding="utf-8") as handle:
                handle.writelines(lines[-MAX_LINES:])
    except Exception:
        pass


def new_tracker() -> str:
    import uuid

    return time.strftime("%y%m%d-%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:4]


def record_error(work: str, detail: str, heal: str = "") -> None:
    _append(ERRORS_PATH, {"type": "error", "work": work, "detail": str(detail)[:300], "heal": heal})
    logging.warning("errorbox[%s]: %s%s", work, str(detail)[:200], f" | heal: {heal}" if heal else "")


def record_message(tracker: str, target: str, title: str, ok: bool, detail: str = "") -> None:
    _append(
        MESSAGES_PATH,
        {
            "type": "message",
            "id": tracker,
            "target": str(target),
            "title": str(title)[:120],
            "ok": bool(ok),
            "detail": str(detail)[:200],
        },
    )


def record_event(kind: str, work: str, detail: str = "") -> None:
    _append(MESSAGES_PATH, {"type": kind, "id": work, "detail": str(detail)[:200]})


def load_messages(limit: int = 40) -> list:
    try:
        with open(MESSAGES_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def missed_works(state: dict, agents: list) -> list:
    now = time.time()
    last_run = state.get("last_run", {})
    missed = []
    for agent in agents:
        interval = getattr(agent, "interval_seconds", 0) or 0
        if interval <= 0:
            continue
        last = last_run.get(agent.name, 0)
        if last and now - last > interval * 1.5:
            hours = interval / 3600
            cadence = f"{hours:g}h" if hours < 48 else f"{hours / 24:g}d"
            missed.append(f"{agent.name}: {int((now - last) / 3600)}h se pending (har {cadence} hona chahiye)")
        elif not last:
            missed.append(f"{agent.name}: kabhi chala hi nahi")
    return missed


def diagnose(result: str) -> list:
    text = (result or "").lower()
    return [fix for needle, fix in DIAGNOSES if needle in text]


def clear_x_token_cache() -> str:
    path = os.path.join(STATE_DIR, "x_oauth.json.enc")
    try:
        if os.path.exists(path):
            os.remove(path)
            return "stale X token cache cleared - fresh refresh next run"
    except Exception as exc:
        logging.warning("errorbox x-cache clear fail: %s", exc)
    return ""


def proactive_scan(state: dict, agents: list) -> None:
    check_expiries(state)
    now = time.time()
    last_run = state.get("last_run", {})
    for agent in agents:
        interval = getattr(agent, "interval_seconds", 0) or 0
        if interval <= 0:
            continue
        last = last_run.get(agent.name, 0)
        if last and now - last > interval * 2 + 3600:
            record_error(agent.name, f"overdue: {int((now - last) / 3600)}h se nahi chala (interval {interval}s)", heal="timer reset")
            last_run[agent.name] = 0
    state["last_run"] = last_run

    import config
    import works

    today_date = time.strftime("%Y-%m-%d", time.gmtime())
    today_state = state.get("today", {})
    hb = state.get("heartbeat", 0)
    bot_alive = hb and now - hb < 7200
    if bot_alive and today_state.get("date") and today_state.get("date") != today_date:
        if state.get("daily_circle_mark") != today_date:
            try:
                old = datetime.date.fromisoformat(today_state["date"])
                cur = datetime.date.fromisoformat(today_date)
                age = (cur - old).days
            except ValueError:
                age = 99
            if age <= 1:
                posted = sum(today_state.get("posted", {}).values())
                failed = sum(today_state.get("failed", {}).values())
                record_event(
                    "new_day",
                    today_date,
                    f"naya posting circle shuru - kal ka score: {posted} posted, {failed} failed",
                )
            else:
                record_error(
                    "daily_circle",
                    f"{age} din se circle stuck (counters date {today_state['date']} ke hain)",
                    heal="date rollover code check karo - naya din counters reset nahi ho raha",
                )
            state["daily_circle_mark"] = today_date

    _pace_probe(state)

    for work in works.CATALOG:
        for key in work.requires:
            if not getattr(config, key, ""):
                record_error("setup", f"missing key {key} for work {work.name}", heal="GitHub secrets me add karo")


def _pace_probe(state: dict) -> None:
    import config
    import works

    now = time.time()
    if time.gmtime(now).tm_hour < 18:
        return
    today_date = time.strftime("%Y-%m-%d", time.gmtime())
    today_state = state.get("today", {})
    if today_state.get("date") != today_date:
        return
    if state.get("pace_mark") == today_date:
        return
    posted = today_state.get("posted", {})
    behind = []
    for work in works.CATALOG:
        if any(not getattr(config, key, "") for key in work.requires):
            continue
        interval = work.interval_seconds or 0
        if interval <= 0:
            continue
        expected = int((now % 86400) // interval)
        if expected < 2:
            continue
        done = posted.get(work.name, 0)
        if done < int(expected * 0.5):
            behind.append(f"{work.name} {done}/{expected}")
    if behind:
        record_event(
            "pace_behind",
            today_date,
            f"din ke ant me pace se piche: {', '.join(behind)} - agli run me executor errors dekho",
        )
    state["pace_mark"] = today_date


async def check_earnings(state: dict) -> list:
    import httpx

    import config

    earnings = state.setdefault("earnings", {})
    events = []

    if config.GUMROAD_ACCESS_TOKEN:
        try:
            async with httpx.AsyncClient(timeout=20) as client:
                res = await client.get(
                    "https://api.gumroad.com/v2/sales",
                    params={"access_token": config.GUMROAD_ACCESS_TOKEN},
                )
            if res.status_code == 200:
                count = len(res.json().get("sales", []))
                prev = earnings.get("gumroad", 0)
                if count > prev:
                    events.append(("gumroad", f"{count - prev} nayi sale! total {count}"))
                earnings["gumroad"] = count
            else:
                record_error("earnings", f"gumroad poll fail HTTP {res.status_code}")
        except Exception as exc:
            record_error("earnings", f"gumroad poll error {type(exc).__name__}")

        try:
            async with httpx.AsyncClient(timeout=20) as client:
                prods = await client.get(
                    "https://api.gumroad.com/v2/products",
                    params={"access_token": config.GUMROAD_ACCESS_TOKEN, "limit": 50},
                )
            if prods.status_code == 200:
                products = prods.json().get("products", [])
                drafts = [p for p in products if not p.get("published", True)]
                if drafts:
                    names = ", ".join((p.get("name") or "?")[:40] for p in drafts[:3])
                    record_error(
                        "gumroad",
                        f"{len(drafts)} product abhi bhi DRAFT me atke hain ({names})",
                        heal="payout method connect + email confirm hona chahiye - next run auto-enable try karega",
                    )
            else:
                record_error("earnings", f"gumroad products poll fail HTTP {prods.status_code}")
        except Exception as exc:
            record_error("earnings", f"gumroad products poll error {type(exc).__name__}")

    if config.BUTTONDOWN_API_KEY:
        try:
            async with httpx.AsyncClient(timeout=20) as client:
                subs = await client.get(
                    "https://api.buttondown.email/v1/subscribers",
                    headers={"Authorization": f"Token {config.BUTTONDOWN_API_KEY}"},
                )
            if subs.status_code == 200:
                count = int(subs.json().get("count", 0))
                prev = earnings.get("buttondown_subs", 0)
                if count > prev and prev:
                    events.append(("buttondown", f"{count - prev} naya subscriber! total {count}"))
                earnings["buttondown_subs"] = count
            else:
                record_error("earnings", f"buttondown poll fail HTTP {subs.status_code}")
        except Exception as exc:
            record_error("earnings", f"buttondown poll error {type(exc).__name__}")

    if config.PRINTIFY_TOKEN:
        try:
            async with httpx.AsyncClient(timeout=20) as client:
                headers = {"Authorization": f"Bearer {config.PRINTIFY_TOKEN}"}
                shops_res = await client.get("https://api.printify.com/v1/shops.json", headers=headers)
                shops = shops_res.json() if shops_res.status_code == 200 else []
                if isinstance(shops, list) and shops:
                    orders_res = await client.get(
                        f"https://api.printify.com/v1/shops/{shops[0]['id']}/orders.json?limit=50",
                        headers=headers,
                    )
                    if orders_res.status_code == 200:
                        data = orders_res.json()
                        count = len(data.get("data", data)) if isinstance(data, dict) else len(data)
                        prev = earnings.get("printify", 0)
                        if count > prev:
                            events.append(("printify", f"{count - prev} naya order! total {count}"))
                        earnings["printify"] = count
                    else:
                        record_error("earnings", f"printify orders fail HTTP {orders_res.status_code}")
        except Exception as exc:
            record_error("earnings", f"printify poll error {type(exc).__name__}")

    for work, detail in events:
        record_event("sale", work, f"\U0001f389 {detail}")
    return events


def load_errors(limit: int = 30) -> list:
    try:
        with open(ERRORS_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
        return [json.loads(line) for line in lines[-limit:] if line.strip()]
    except Exception:
        return []


def rebuild_daily_bomb_file() -> str:
    import config

    today = time.strftime("%Y-%m-%d", time.gmtime())
    bombs_dir = os.path.join(config.STATE_DIR, "bombs")
    os.makedirs(bombs_dir, exist_ok=True)
    path = os.path.join(bombs_dir, f"{today}.md")

    def _read_today(path_ledger: str) -> list:
        try:
            with open(path_ledger, encoding="utf-8") as handle:
                return [
                    json.loads(line)
                    for line in handle
                    if line.strip() and today in line
                ]
        except OSError:
            return []

    errors = _read_today(ERRORS_PATH)
    events = _read_today(MESSAGES_PATH)

    def _ist(ts: str) -> str:
        try:
            utc = datetime.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")
            return (utc + datetime.timedelta(hours=5, minutes=30)).strftime("%I:%M %p")
        except ValueError:
            return "?"

    by_work = {}
    for entry in errors:
        by_work.setdefault(entry.get("work", "?"), []).append(entry)

    by_kind = {}
    for entry in events:
        by_kind.setdefault(entry.get("type", "?"), []).append(entry)

    lines = [f"# \U0001f4a3 BOMB TRACKER \u2014 {today}", ""]
    lines.append(f"Updated: {time.strftime('%I:%M %p', time.gmtime())} UTC | Errors: {len(errors)} | Events: {len(events)}")
    lines.append("")

    lines.append(f"## \U0001f534 ERRORS ({len(errors)})")
    lines.append("")
    if by_work:
        for work in sorted(by_work, key=lambda w: -len(by_work[w])):
            items = by_work[work]
            lines.append(f"### {work} ({len(items)})")
            for item in items:
                lines.append(f"- [{_ist(item.get('ts', ''))}] {item.get('detail', '')[:200]}")
                if item.get("heal"):
                    lines.append(f"  - \U0001f527 heal: {item['heal'][:150]}")
            lines.append("")
    else:
        lines.append("Aaj koi error nahi mila \u2705")
        lines.append("")

    lines.append(f"## \U0001f4e1 BOMBS/EVENTS ({len(events)})")
    lines.append("")
    for kind in sorted(by_kind, key=lambda k: -len(by_kind[k])):
        items = by_kind[kind]
        sample = items[-1].get("detail", "")[:120]
        lines.append(f"- **{kind}**: {len(items)}x (last: {sample})")
    lines.append("")

    lines.append("## \U0001f3af FIX LIST (aaj ke open issues)")
    lines.append("")
    seen = set()
    fix_count = 0
    for entry in reversed(errors):
        key = (entry.get("work"), entry.get("detail", "")[:60])
        if key in seen:
            continue
        seen.add(key)
        fix_count += 1
        lines.append(f"- [ ] {entry.get('work')}: {entry.get('detail', '')[:150]}")
    if not fix_count:
        lines.append("- Kuch fix karna nahi hai \u2705")
    lines.append("")

    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError:
        logging.exception("bomb tracker file write fail")
    return path

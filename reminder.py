"""Reminder Manager - sab 21 works ka COMMON manager.

Pending manual kaam yaad dilata rehta hai:
1. Missing keys/secrets (works.CATALOG requires vs env)
2. Manual escalations (managers ke "key missing / setup" errors)
3. Token expiries (errorbox.KNOWN_EXPIRIES + state key_expiry)
4. Stale approvals (Yes/No cards 24h+ se pending)
5. User-added manual tasks (/remind se)

Har item 24h baad dubara remind hota hai - ek batch message me.
Har scan state/reminders/latest.md + state/pending_manual.json update karta hai.
Auditor is manager ko bhi audit karta hai (file stale = RED).
"""

import json
import os
import re
import time

import config
import errorbox
import managers

STATE_PATH = os.path.join(config.STATE_DIR, "state.json")
PENDING_PATH = os.path.join(config.STATE_DIR, "pending_manual.json")
REMIND_DIR = os.path.join(config.STATE_DIR, "reminders")
REMIND_INTERVAL = 24 * 3600
DIGEST_INTERVAL = 3 * 3600

SEED_ITEMS = [
    {"id": "channel_dp", "title": "Telegram channel ki DP banao/set karo", "category": "other"},
    {"id": "subscriber_unlock", "title": "Channel subscriber-unlock monetization setup", "category": "monetization"},
    {"id": "promotion", "title": "Channel/site promotion karo (audience badhao)", "category": "monetization"},
]


def _load_state() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, ValueError) as exc:
        errorbox.record_error(
            "reminder",
            f"state.json unreadable - reminder blind: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state_store.save next run pe repair karega",
        )
        return {}


def _load_pending() -> dict:
    try:
        with open(PENDING_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict) and "items" in data:
            return data
    except ValueError as exc:
        salvaged = _salvage_pending()
        errorbox.record_error(
            "reminder",
            f"pending_manual.json CORRUPT - {'salvage ok' if salvaged else 'reminder list reset'}: {str(exc)[:100]}",
            heal="corrupt file .corrupt- backup me safe hai - seeds agle scan me wapas aa jayenge",
        )
        if salvaged:
            return salvaged
    except OSError:
        pass
    return {"items": []}


def _salvage_pending() -> dict:
    import re as _re

    try:
        with open(PENDING_PATH, encoding="utf-8") as handle:
            raw = handle.read()
        try:
            os.replace(PENDING_PATH, PENDING_PATH + ".corrupt-" + time.strftime("%Y%m%d-%H%M%S"))
        except OSError:
            pass
        cleaned = _re.sub(
            r"<<<<<<<[^\n]*\n(.*?)\n=======\n(.*?)\n>>>>>>>[^\n]*\n",
            lambda m: m.group(2) + "\n",
            raw,
            flags=_re.S,
        )
        data = json.loads(cleaned)
        if isinstance(data, dict) and "items" in data:
            _save_pending(data)
            return data
    except Exception:
        pass
    return {}


def _save_pending(data: dict) -> None:
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        tmp = PENDING_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
        os.replace(tmp, PENDING_PATH)
    except Exception as exc:
        import logging

        try:
            import errorbox

            errorbox.record_error("reminder", f"pending save fail: {type(exc).__name__}: {str(exc)[:120]}")
        except Exception:
            pass
        logging.warning("pending save fail: %s", exc)


def _now() -> float:
    return time.time()


def _item(items: list, item_id: str) -> dict | None:
    for item in items:
        if item.get("id") == item_id:
            return item
    return None


def _ensure(items: list, item_id: str, title: str, category: str) -> dict:
    item = _item(items, item_id)
    if item is None:
        item = {
            "id": item_id,
            "title": title[:150],
            "category": category,
            "since": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "last_reminded": 0,
            "status": "open",
        }
        items.append(item)
    else:
        if item.get("status") == "done" and category != "approval":
            return item
        if not item.get("parked"):
            item["status"] = "open"
        if title:
            item["title"] = title[:150]
    return item


def _auto_resolve(items: list, state: dict) -> int:
    resolved = 0
    now = _now()
    for item in items:
        if item.get("status") == "done":
            continue
        item_id = item.get("id", "")
        if item.get("parked") and not item_id.startswith("expiry:"):
            continue
        try:
            if item_id.startswith("key:"):
                _, work, key = item_id.split(":", 2)
                if os.environ.get(key):
                    item["status"] = "done"
                    item["done_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                    item["resolved"] = "auto: key ab available hai"
                    resolved += 1
            elif item_id.startswith("approval:"):
                pid = item_id.split(":", 1)[1]
                pending_ids = {p.get("id") for p in (state.get("pending", []) or [])}
                if pid not in pending_ids:
                    item["status"] = "done"
                    item["resolved"] = "auto: approval clear ho gaya"
                    resolved += 1
            elif item_id.startswith("setup:"):
                work = item_id.split(":", 1)[1].rsplit(":", 1)[0]
                still = any(
                    any(m in e.get("detail", "").lower() for m in managers.SETUP_MARKERS)
                    for e in errorbox.load_errors(400)
                    if e.get("work") == work
                )
                if not still:
                    item["status"] = "done"
                    item["resolved"] = "auto: setup error ledger me nahi raha"
                    resolved += 1
            elif item_id.startswith("expiry:"):
                key = item_id.split(":", 1)[1]
                ts = errorbox.KNOWN_EXPIRIES.get(key) or (state.get("key_expiry", {}) or {}).get(key)
                if ts:
                    try:
                        if errorbox._parse_utc(ts) - now > 48 * 3600:
                            item["status"] = "done"
                            item["resolved"] = "auto: token renew ho gaya"
                            resolved += 1
                    except Exception:
                        pass
        except Exception as exc:
            errorbox.record_error(
                "reminder",
                f"auto-resolve fail ({item_id}): {type(exc).__name__}: {str(exc)[:100]}",
            )
    return resolved


def scan() -> dict:
    data = _load_pending()
    items = list(data.get("items", []))
    found = 0

    state = _load_state()
    _auto_resolve(items, state)

    # 1. Missing required keys (works.CATALOG.requires vs env)
    try:
        import works

        for w in works.CATALOG:
            for key in getattr(w, "requires", []) or []:
                if not os.environ.get(key):
                    _ensure(
                        items,
                        f"key:{w.name}:{key}",
                        f"{w.name}: secret {key} missing - add karo",
                        "key",
                    )
                    found += 1
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"works catalog scan fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="works.py import error dekho",
        )

    # 2. Manual escalations (managers classification)
    try:
        for e in errorbox.load_errors(400):
            detail = e.get("detail", "").lower()
            if any(m in detail for m in managers.SETUP_MARKERS):
                _ensure(
                    items,
                    f"setup:{e.get('work', '?')}:{e.get('detail', '')[:60].strip().lower()}",
                    f"{e.get('work', '?')}: setup/secret fail - {e.get('detail', '')[:100]}",
                    "setup",
                )
                found += 1
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"escalation scan fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/errors.jsonl check karo",
        )

    # 3. Token expiries (expired ya 48h me expire hone wale)
    try:
        expiries = dict(errorbox.KNOWN_EXPIRIES)
        expiries.update(state.get("key_expiry", {}))
        now = _now()
        for key, ts in expiries.items():
            try:
                left = errorbox._parse_utc(ts) - now
            except Exception:
                continue
            if left < 30 * 86400:
                if left < 0:
                    label = "EXPIRED"
                elif left < 48 * 3600:
                    label = f"{int(left // 3600)}h me expire"
                else:
                    label = f"{int(left // 86400)} din me expire - pehle se plan karo"
                _ensure(
                    items,
                    f"expiry:{key}",
                    f"{key} {label} ({ts}) - re-auth karo",
                    "expiry",
                )
                found += 1
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"expiry scan fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="errorbox.KNOWN_EXPIRIES check karo",
        )

    # 4. Stale approvals (24h+ se Yes/No pending) - age pending_reminders first_seen se
    try:
        now = _now()
        pending_props = {p.get("id"): p for p in (state.get("pending", []) or [])}
        for pid, info in (state.get("pending_reminders") or {}).items():
            first = info.get("first_seen", 0) or 0
            if not first or now - first <= 24 * 3600:
                continue
            if pid not in pending_props:
                continue
            prop = pending_props[pid]
            _ensure(
                items,
                f"approval:{pid}",
                f"Approval pending 24h+: {prop.get('title', pid)[:100]}",
                "approval",
            )
            found += 1
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"approval scan fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state['pending'] structure check karo",
        )

    # 5. Seed items - hamesha ensure (jab tak done na mark ho)
    done_ids = {i["id"] for i in data.get("items", []) if i.get("status") == "done"}
    for seed in SEED_ITEMS:
        if seed["id"] in done_ids:
            continue
        existing = _item(items, seed["id"])
        if existing is None:
            _ensure(items, seed["id"], seed["title"], seed["category"])
            found += 1

    seen_titles = set()
    deduped = []
    for i in sorted(items, key=lambda x: x.get("since", ""), reverse=True):
        key = (i.get("category"), i.get("title", "")[:80])
        m = re.match(r"\[live:(\w+)\]", i.get("title", ""))
        if i.get("category") == "fix_order" and m:
            key = ("fix_order", f"[live:{m.group(1)}]")
        if key in seen_titles:
            continue
        seen_titles.add(key)
        deduped.append(i)
    items = deduped

    from datetime import datetime as _dt

    seed_ids = {s["id"] for s in SEED_ITEMS}
    order_cutoff = time.time() - 3 * 86400
    done_cutoff = time.time() - 3 * 86400
    kept = []
    for i in items:
        if (
            i.get("status") != "done"
            and i.get("category") == "fix_order"
            and i.get("id") not in seed_ids
        ):
            try:
                since_ts = _dt.fromisoformat(
                    str(i.get("since", "")).replace("Z", "+00:00")
                ).timestamp()
            except (ValueError, TypeError):
                since_ts = None
            if since_ts and since_ts < order_cutoff:
                continue
        if i.get("status") == "done" and i.get("id") not in seed_ids:
            try:
                done_ts = _dt.fromisoformat(
                    str(i.get("done_at", "")).replace("Z", "+00:00")
                ).timestamp()
            except (ValueError, TypeError):
                done_ts = None
            if done_ts and done_ts < done_cutoff:
                continue
        kept.append(i)
    items = kept
    parked_items = [i for i in items if i.get("parked")]
    others = [i for i in items if not i.get("parked")]
    if len(others) > 80:
        others = others[:80]
    items = parked_items + others

    open_count = sum(
        1 for i in items if i.get("status") != "done" and not i.get("parked")
    )
    data["items"] = items
    data["updated"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    _save_pending(data)

    try:
        os.makedirs(REMIND_DIR, exist_ok=True)
    except OSError as exc:
        errorbox.record_error(
            "reminder", f"remind dir create fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/ writable hai?",
        )
    ist = time.strftime("%H:%M", time.gmtime(_now() + 5 * 3600 + 30 * 60))
    lines = [
        f"# 🔔 REMINDER MANAGER — {time.strftime('%Y-%m-%d')}",
        "",
        f"Updated: {ist} IST | Pending manual: {open_count} | Naye scan me: {found}",
        "",
    ]
    by_cat = {}
    for item in items:
        if item.get("status") == "done" or item.get("parked"):
            continue
        by_cat.setdefault(item.get("category", "other"), []).append(item)
    for cat in ("key", "setup", "expiry", "approval", "payment", "monetization", "other"):
        for item in by_cat.get(cat, []):
            since = item.get("since", "?")[:10]
            lines.append(f"- [{cat}] {item['title']} (since {since}, id: {item['id']})")
    if not open_count:
        lines.append("- Kuch pending nahi ✅")
    if parked_items:
        lines.append("")
        lines.append(f"Park kiye hue ({len(parked_items)}) - abhi nahi, baad me:")
        for item in parked_items:
            lines.append(f"- [parked] {item['title']}")
    lines.append("")
    try:
        with open(os.path.join(REMIND_DIR, "latest.md"), "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError as exc:
        errorbox.record_error(
            "reminder",
            f"reminder file write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/ writable hai?",
        )

    _write_manual_pending(items, open_count)

    return {"path": os.path.join(REMIND_DIR, "latest.md"), "items": items, "open": open_count, "found": found}


def _write_manual_pending(items: list, open_count: int) -> None:
    import datetime

    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# 📋 MANUAL PENDING — always-ready list",
        "",
        f"Updated: {ts} | Open: {open_count}",
        "",
        "Master file (owner ka poora history): [MANUAL_ONCE.md](https://github.com/architkansra/Telegram/blob/main/MANUAL_ONCE.md)",
        "",
    ]
    open_items = [
        item for item in items
        if item.get("status") != "done" and not item.get("parked")
    ]
    fix_counts: dict = {}
    plain_items = []
    import re as _re

    for item in open_items:
        match = _re.match(r"\[live:(\w+)\]", item["title"])
        if match:
            work = match.group(1)
            if work not in fix_counts:
                fix_counts[work] = {"count": 0, "sample": item}
            fix_counts[work]["count"] += 1
        else:
            plain_items.append(item)
    rank = 0
    for item in plain_items:
        rank += 1
        cat = item.get("category", "other")
        since = item.get("since", "?")[:10]
        lines.append(f"{rank}. [{cat}] {item['title']} _(since {since})_")
    for work, info in fix_counts.items():
        rank += 1
        title = _re.sub(r"^\[live:\w+\]\s*", "", info["sample"]["title"])
        since = info["sample"].get("since", "?")[:10]
        lines.append(f"{rank}. [fix_order] {work}: {title[:90]} _(x{info['count']} repeat, since {since})_")
    if not plain_items and not fix_counts:
        lines.append("- Kuch pending nahi ✅")
    lines.append("")
    lines.append("> Kaam hone pe MANUAL_ONCE.md me [x] karo — bot agle scan me ise hata dega.")
    try:
        with open(os.path.join(config.STATE_DIR, "manual_pending.md"), "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines))
    except OSError as exc:
        errorbox.record_error(
            "reminder",
            f"manual_pending write fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="state/ writable hai?",
        )


def due_items(items: list) -> list:
    now = _now()
    due = []
    for item in items:
        if item.get("status") == "done" or item.get("parked"):
            continue
        last = item.get("last_reminded", 0) or 0
        if now - last >= REMIND_INTERVAL:
            due.append(item)
    return due


def run_scan() -> str:
    result = scan()
    due = due_items(result["items"])
    if not due:
        return ""
    now_ts = time.time()
    data = _load_pending()
    if now_ts - float(data.get("last_digest", 0) or 0) < DIGEST_INTERVAL:
        return ""
    data["last_digest"] = now_ts
    try:
        _save_pending(data)
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"last_digest save fail: {type(exc).__name__}: {str(exc)[:100]}",
        )
    lines = ["🔔 REMINDER — pending manual kaam (har 3 ghante digest):", ""]
    by_cat = {}
    for item in due:
        by_cat.setdefault(item.get("category", "other"), []).append(item)
    for cat in ("key", "setup", "expiry", "approval", "payment", "monetization", "other"):
        for item in by_cat.get(cat, []):
            lines.append(f"• [{cat}] {item['title']}")
            lines.append("")
    lines.append("")
    lines.append("Done hone pe: /reminddone <id>  |  List: /reminders")
    now = time.time()
    try:
        data = _load_pending()
        for item in data.get("items", []):
            if item.get("status") != "done" and any(d["id"] == item["id"] for d in due):
                item["last_reminded"] = now
        _save_pending(data)
    except Exception as exc:
        errorbox.record_error(
            "reminder",
            f"last_reminded update fail: {type(exc).__name__}: {str(exc)[:100]}",
        )
    try:
        errorbox.record_event("manual_reminder", "reminder", f"{len(due)} pending items remind kiye")
    except Exception:
        pass
    return "\n".join(lines)


def add_item(title: str, category: str = "other") -> str:
    import hashlib
    import re

    m = re.match(r"\[([a-z_:-]+)\]", title or "")
    key = m.group(1) if m else (title or "")
    item_id = "user:" + hashlib.sha1(key.encode()).hexdigest()[:12]
    data = _load_pending()
    items = data.setdefault("items", [])
    for it in items:
        if it.get("id") == item_id and it.get("status", "open") == "open":
            it["title"] = title
            it["last_seen"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            _save_pending(data)
            return item_id
    _ensure(items, item_id, title, category)
    _save_pending(data)
    return item_id


def done_item(query: str) -> str:
    data = _load_pending()
    items = data.get("items", [])
    target = None
    for item in items:
        if item.get("id") == query:
            target = item
            break
    if target is None:
        low = query.lower()
        for item in items:
            if low in item.get("title", "").lower():
                target = item
                break
    if target is None:
        return ""
    target["status"] = "done"
    target["done_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    _save_pending(data)
    errorbox.record_event("manual_done", "reminder", f"done: {target['title'][:100]}")
    return target["title"]


def result_path() -> str:
    return os.path.join(REMIND_DIR, "latest.md")


def list_text() -> str:
    result = scan()
    try:
        with open(result["path"], encoding="utf-8") as handle:
            return handle.read()[:3900]
    except OSError:
        return "Reminder list nahi ban payi - bomb ledger dekho"

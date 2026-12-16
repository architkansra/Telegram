import hashlib
import json
import os
import time
from datetime import datetime, timezone

import httpx

import config

STATE_DIR = os.path.join(config.STATE_DIR, "deal_radar")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
DRAFTS_PATH = os.path.join(STATE_DIR, "drafts.jsonl")
TIMEOUT = 20
UA = "Mozilla/5.0 (compatible; SaanchitAgents/1.0; +https://t.me/saanchitagents)"

WATCH_SITES = (
    ("amazon_deals", "https://www.amazon.in/gp/goldbox", "Amazon India gold-box deals"),
    ("appsumo", "https://appsumo.com/deals/", "AppSumo AI tool lifetime deals"),
    ("itchio_sales", "https://itch.io/sales", "itch.io game and asset sales"),
    ("producthunt", "https://www.producthunt.com", "Product Hunt fresh AI launches"),
)


def _fingerprint(response: httpx.Response) -> str:
    etag = response.headers.get("etag", "")
    modified = response.headers.get("last-modified", "")
    if etag or modified:
        return f"hdr:{hashlib.sha256((etag + modified).encode()).hexdigest()[:16]}"
    body = response.content[:20000]
    return f"body:{hashlib.sha256(body).hexdigest()[:16]}"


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


def _append_draft(site: str, label: str, url: str) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "site": site,
            "topic": f"deal watch: {label}",
            "url": url,
            "status": "changed",
        }
        with open(DRAFTS_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def draft_topics(limit: int = 3) -> list[str]:
    try:
        with open(DRAFTS_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
    except OSError:
        return []
    now = time.time()
    out = []
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except Exception:
            continue
        ts = entry.get("ts", "")
        try:
            age = now - datetime.fromisoformat(ts).timestamp()
        except Exception:
            continue
        if age > 7 * 24 * 3600:
            break
        topic = str(entry.get("topic", "")).strip()
        if topic and topic not in out:
            out.append(topic)
        if len(out) >= limit:
            break
    return out


async def run_once() -> dict:
    state = _load_state()
    changed = 0
    checked = 0
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True, headers={"User-Agent": UA}) as client:
        for site, url, label in WATCH_SITES:
            try:
                response = await client.get(url)
            except Exception as exc:
                _record(site, f"fetch fail: {type(exc).__name__}: {str(exc)[:90]}", error=True)
                continue
            if response.status_code != 200:
                _record(site, f"non-200 ({response.status_code}) - is run me skip", error=True)
                continue
            checked += 1
            fingerprint = _fingerprint(response)
            previous = (state.get("sites") or {}).get(site, {})
            if previous.get("fingerprint") and previous["fingerprint"] != fingerprint:
                changed += 1
                _append_draft(site, label, url)
                _record(site, f"page change pakda - draft ban gaya: {label}")
            state.setdefault("sites", {})[site] = {
                "fingerprint": fingerprint,
                "checked": datetime.now(timezone.utc).isoformat(),
            }
    state["last_run"] = datetime.now(timezone.utc).isoformat()
    state["last_changed"] = changed
    _save_state(state)
    try:
        import errorbox

        errorbox.record_event(
            "deal_radar",
            "cycle",
            f"checked {checked}/{len(WATCH_SITES)} pages, {changed} change pakde",
        )
    except Exception:
        pass
    return {"checked": checked, "changed": changed, "drafts": draft_topics(5)}


def _record(site: str, note: str, error: bool = False) -> None:
    try:
        import errorbox

        if error:
            errorbox.record_error("deal_radar", f"{site}: {note}", heal="agle run me dobara try hoga")
        else:
            errorbox.record_event("deal_radar", site, note)
    except Exception:
        pass

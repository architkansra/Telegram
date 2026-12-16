"""Content Rewards campaign radar — public /campaigns page se live campaign data.

Zero-cost, no login, no browser: Next.js flight payload me dehydrated
React Query cache hoti hai jisme poore campaign objects hain
(budget, ratePer1kLabel, platforms, maxPayoutCents). Naya ya bade-budget
campaign dikhe to drafts + events me record hota hai.
"""

import json
import os
import re
from datetime import datetime, timezone

import httpx

import config

STATE_DIR = os.path.join(config.STATE_DIR, "cr_radar")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
DRAFTS_PATH = os.path.join(STATE_DIR, "drafts.jsonl")
CAMPAIGNS_URL = "https://contentrewards.com/campaigns"
TIMEOUT = 25
UA = "Mozilla/5.0 (compatible; SaanchitAgents/1.0; +https://t.me/saanchitagents)"
BIG_BUDGET_USD = 2000.0
MAX_SEEN = 500


def _parse_campaigns(html: str) -> list[dict]:
    raw = html.replace('\\"', '"').replace("\\\\n", " | ").replace("\\\\u0026", "&")
    starts = [m.start() for m in re.finditer(r'\{"campaign":\{', raw)]
    dec = json.JSONDecoder()
    out, seen = [], set()
    for start in starts:
        try:
            obj, _ = dec.raw_decode(raw[start:])
            camp = obj.get("campaign") or {}
        except Exception:
            continue
        cid = camp.get("id") or camp.get("brand")
        if not cid or cid in seen:
            continue
        seen.add(cid)
        out.append(camp)
    out.sort(key=lambda c: c.get("availableBudgetRaw") or 0, reverse=True)
    return out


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


def _append_draft(entry: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(DRAFTS_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def _record(component: str, note: str, error: bool = False) -> None:
    try:
        import errorbox

        if error:
            errorbox.record_error("cr_radar", f"{component}: {note}", heal="agle run me dobara try hoga")
        else:
            errorbox.record_event("cr_radar", component, note)
    except Exception:
        pass


def _fmt(camp: dict) -> str:
    rate = (camp.get("ratePer1kLabel") or "?").lstrip("$")
    left = camp.get("availableBudgetRaw") or 0
    platforms = camp.get("platforms") or []
    plats = ",".join(p if isinstance(p, str) else str(p.get("name", "")) for p in platforms)
    apply_note = " [application required]" if camp.get("requiresApplication") else ""
    return f"{camp.get('brand', '?')} — ${left:,.0f} bacha, {rate}/1k, {plats}{apply_note}"


async def run_once() -> dict:
    state = _load_state()
    seen = state.get("seen") or {}
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True, headers={"User-Agent": UA}) as client:
        try:
            response = await client.get(CAMPAIGNS_URL)
        except Exception as exc:
            _record("fetch", f"{type(exc).__name__}: {str(exc)[:90]}", error=True)
            return {"fetched": False, "new": 0, "big": 0}
        if response.status_code != 200:
            _record("fetch", f"non-200 ({response.status_code}) - is run me skip", error=True)
            return {"fetched": False, "new": 0, "big": 0}
    campaigns = _parse_campaigns(response.text)
    new, big = [], []
    for camp in campaigns:
        cid = str(camp.get("id") or camp.get("brand"))
        budget = camp.get("availableBudgetRaw") or 0
        if cid not in seen:
            new.append(camp)
            seen[cid] = {
                "brand": camp.get("brand"),
                "budget": budget,
                "ts": datetime.now(timezone.utc).isoformat(),
            }
        if budget >= BIG_BUDGET_USD:
            big.append(camp)
    for camp in new:
        _append_draft({
            "ts": datetime.now(timezone.utc).isoformat(),
            "site": "content_rewards",
            "topic": f"CR campaign join karo: {_fmt(camp)}",
            "url": CAMPAIGNS_URL,
            "status": "new_campaign",
        })
        _record("new", _fmt(camp))
    if len(seen) > MAX_SEEN:
        ordered = sorted(seen.items(), key=lambda kv: kv[1].get("ts", ""), reverse=True)
        seen = dict(ordered[:MAX_SEEN])
    state["seen"] = seen
    state["last_run"] = datetime.now(timezone.utc).isoformat()
    state["last_count"] = len(campaigns)
    state["last_new"] = len(new)
    _save_state(state)
    top = [_fmt(c) for c in campaigns[:3]]
    _record("cycle", f"{len(campaigns)} campaigns live, {len(new)} naye, {len(big)} bade-budget")
    return {"fetched": True, "count": len(campaigns), "new": len(new), "big": len(big), "top": top}


def draft_topics(limit: int = 3) -> list[str]:
    try:
        with open(DRAFTS_PATH, encoding="utf-8") as handle:
            lines = handle.readlines()
    except OSError:
        return []
    out = []
    for line in reversed(lines):
        try:
            entry = json.loads(line)
        except Exception:
            continue
        topic = str(entry.get("topic", "")).strip()
        if topic and topic not in out:
            out.append(topic)
        if len(out) >= limit:
            break
    return out

"""POSTING SCHEDULE (R277) — 3-7 PM IST daily, 4 hourly slots, round-robin campaigns.

Rules (user-defined):
  - Posting window: 15:00-19:00 IST, 4 slots (15,16,17,18 baje)
  - Har slot me agle batch ke campaign ka 1 video post (IG+YT, platform guard se)
  - Har campaign ko din me max 1 video
  - Day 1: campaigns 1-4, Day 2: 5-8 ... sab cover → pointer restart (naye joined aage jude rehte hain)
  - 7 PM ke baad: posting OFF — sirf NEXT-DAY PREP (clips ready rakho)
  - Missed slot (bot down) → agli slot me wo campaign pehle

State: state/posting_schedule.json
Ticker: poster micro-run (10 min) + main bot cycle.
"""

import json
import os
from datetime import datetime, timedelta, timezone

import config

SCHEDULE_PATH = os.path.join(config.STATE_DIR, "posting_schedule.json")
SLOTS_IST = (15, 16, 17, 18)
WINDOW_END = 19
BATCH_SIZE = 4

IST = timezone(timedelta(hours=5, minutes=30))


def _now_ist():
    return datetime.now(IST)


def _load() -> dict:
    try:
        with open(SCHEDULE_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save(data: dict) -> None:
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(SCHEDULE_PATH, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
    except OSError:
        pass


async def instant_commit() -> bool:
    try:
        import executors

        if not os.path.exists(SCHEDULE_PATH):
            return False
        with open(SCHEDULE_PATH, encoding="utf-8") as handle:
            return await executors.commit_site_file(
                "state/posting_schedule.json", handle.read()
            )
    except Exception:
        return False


def _queue() -> list[dict]:
    """Joined campaigns join-order me (naye last me)."""
    try:
        import campaign_radar

        return campaign_radar.joined_campaigns()
    except Exception:
        return []


def _today_key() -> str:
    return _now_ist().strftime("%Y-%m-%d")


def _new_day(state: dict, queue: list[dict]) -> None:
    pointer = state.get("pointer", 0) % max(len(queue), 1)
    batch = [queue[(pointer + i) % len(queue)] for i in range(min(BATCH_SIZE, len(queue)))]
    state["day"] = _today_key()
    state["batch"] = [c.get("brand", "?") for c in batch]
    state["slots_posted"] = 0
    state["posted_today"] = {}
    state["pointer"] = (pointer + len(batch)) % max(len(queue), 1)
    state["queue_len"] = len(queue)


def current_status() -> dict:
    state = _load()
    now = _now_ist()
    return {
        "day": state.get("day"),
        "batch": state.get("batch", []),
        "slots_posted": state.get("slots_posted", 0),
        "posted_today": state.get("posted_today", {}),
        "pointer": state.get("pointer", 0),
        "queue_len": state.get("queue_len", 0),
        "now_ist": now.strftime("%H:%M"),
        "window": f"{SLOTS_IST[0]}:00-{WINDOW_END}:00 IST",
        "in_window": SLOTS_IST[0] <= now.hour < WINDOW_END,
        "prep_mode": now.hour >= WINDOW_END or now.hour < SLOTS_IST[0],
    }


async def tick(bot=None) -> dict:
    """Har ticker call pe: slot due → post; window ke bahar → prep."""
    import errorbox

    queue = _queue()
    if not queue:
        return {"action": "idle", "reason": "koi campaign joined nahi"}
    state = _load()
    now = _now_ist()
    if state.get("day") != _today_key():
        _new_day(state, queue)
        _save(state)
        await instant_commit()

    if now.hour >= WINDOW_END or now.hour < SLOTS_IST[0]:
        await _prep_next_day(state, queue, errorbox)
        return {"action": "prep", "slots_posted": state.get("slots_posted", 0)}

    slot_index = now.hour - SLOTS_IST[0]
    slots_posted = state.get("slots_posted", 0)
    if slot_index < slots_posted:
        return {"action": "idle", "reason": "is slot ka post ho chuka"}

    batch = state.get("batch", [])
    if slots_posted >= len(batch):
        return {"action": "idle", "reason": "aaj ke batch ke saare slots done"}

    campaign_brand = batch[slots_posted]
    result = await _post_campaign_clip(campaign_brand, state, bot)
    if result.get("posted"):
        state["slots_posted"] = slots_posted + 1
        state.setdefault("posted_today", {})[campaign_brand] = result
        errorbox.record_event(
            "schedule_post", "posting_schedule",
            f"slot {SLOTS_IST[slots_posted]}:00 → {campaign_brand} ({result.get('platforms', '')})",
        )
    else:
        errorbox.record_error(
            "posting_schedule",
            f"slot {SLOTS_IST[slots_posted]}:00 post fail: {campaign_brand} — {str(result.get('reason', '?'))[:80]}",
            heal="agle slot pe dobara try hoga",
        )
    _save(state)
    await instant_commit()
    return {"action": "post", "campaign": campaign_brand, **result}


async def _prep_next_day(state: dict, queue: list[dict], errorbox) -> None:
    """7 PM ke baad: kal ke batch ke campaigns ke clips ready rakho (1 clip/tick)."""
    try:
        import clip_pipeline

        pointer = state.get("pointer", 0) % max(len(queue), 1)
        next_batch = [queue[(pointer + i) % len(queue)] for i in range(min(BATCH_SIZE, len(queue)))]
        ready = {m.get("campaign", "").lower() for m in clip_pipeline.ready_clips(limit=50)}
        for camp in next_batch:
            brand = camp.get("brand", "")
            if brand.lower() in ready:
                continue
            result = clip_pipeline.run_once(max_clips=1, preferred_brand=brand)
            if result.get("made"):
                errorbox.record_event(
                    "schedule_prep", "posting_schedule",
                    f"kal ke liye clip ready: {brand}",
                )
                await instant_commit()
            break
    except Exception as exc:
        try:
            errorbox.record_error(
                "posting_schedule",
                f"prep fail: {type(exc).__name__}: {str(exc)[:100]}",
                heal="agle tick pe dobara",
            )
        except Exception:
            pass


async def _post_campaign_clip(brand: str, state: dict, bot=None) -> dict:
    """Batch campaign ka ready clip post karo (platform guard posters me hai)."""
    import clip_pipeline

    clips = [c for c in clip_pipeline.ready_clips(limit=50) if c.get("campaign", "").lower() == brand.lower()]
    if not clips:
        made = clip_pipeline.run_once(max_clips=1, preferred_brand=brand)
        if not made.get("made"):
            return {"posted": False, "reason": "clip ready nahi tha, prep me banega"}
        clips = [c for c in clip_pipeline.ready_clips(limit=50) if c.get("campaign", "").lower() == brand.lower()]
        if not clips:
            return {"posted": False, "reason": "clip bana par manifest me nahi mila"}
    clip = clips[-1]
    posted, platforms, links = False, [], {}
    try:
        import ig_poster

        if await ig_poster.post_reel(clip):
            posted = True
            platforms.append("instagram")
            links["instagram"] = clip.get("last_link", "")
    except Exception:
        pass
    try:
        import yt_poster

        if await yt_poster.post_video(clip):
            posted = True
            platforms.append("youtube")
            links["youtube"] = clip.get("last_link", "")
    except Exception:
        pass
    if not posted:
        return {"posted": False, "reason": "dono platform dry-run/fail (DRY_RUN flags check karo)"}
    return {"posted": True, "platforms": "+".join(platforms), "links": links}

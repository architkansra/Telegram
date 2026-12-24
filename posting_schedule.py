"""POSTING SCHEDULE — owner-approved clips with unlimited daily posts.

Rules:
  - No daily post-count limit.
  - One successful post per campaign per day.
  - Campaigns are visited round-robin; failures are isolated and listed.
  - Every publish requires a persistent owner Yes/No approval.
  - Successful posts are at least 90 minutes apart.
  - Rejection deletes the clip and queues an improved glitch-check remake.
"""

import json
import os
import uuid
from datetime import datetime, timedelta, timezone

import config

SCHEDULE_PATH = os.path.join(config.STATE_DIR, "posting_schedule.json")
SLOTS_IST = (15, 16, 17, 18)
WINDOW_END = 19
BATCH_SIZE = 4
YT_RETRY_MAX = 3
IG_RETRY_MAX = 3
MIN_POST_GAP_MIN = 90
YT_STAGGER_MIN = MIN_POST_GAP_MIN
ROUND_READY_THRESHOLD = 0.5
DAILY_POST_LIMIT = None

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


async def instant_commit(force: bool = False) -> bool:
    try:
        import executors

        if not os.path.exists(SCHEDULE_PATH):
            return False
        with open(SCHEDULE_PATH, encoding="utf-8") as handle:
            return await executors.commit_site_file(
                "state/posting_schedule.json", handle.read(), force=force
            )
    except Exception:
        return False


def _queue() -> list[dict]:
    try:
        import campaign_radar

        return campaign_radar.eligible_joined_campaigns()
    except Exception:
        return []


def _today_key() -> str:
    return _now_ist().strftime("%Y-%m-%d")


def _brand(campaign: dict) -> str:
    return str(campaign.get("brand") or "?")


def _key(campaign: dict) -> str:
    return str(campaign.get("id") or _brand(campaign)).lower()


def _available(campaign: dict) -> bool:
    value = str(campaign.get("availability") or campaign.get("status") or "available").lower()
    return value not in {"paused", "unavailable", "inactive", "disabled", "rejected"}


def _new_day(state: dict, queue: list[dict]) -> None:
    try:
        pointer = int(state.get("pointer", 0) or 0) % max(len(queue), 1)
    except (TypeError, ValueError):
        pointer = 0
    state["day"] = _today_key()
    state["batch"] = []
    state["slots_posted"] = 0
    state["posted_today"] = {}
    state["failed_campaigns"] = {}
    state["attempted_today"] = []
    state["pointer"] = pointer
    state["queue_len"] = len(queue)
    state["pending_approval"] = None
    state["pending_yt"] = None
    state["pending_ig"] = None


def current_status() -> dict:
    state = _load()
    now = _now_ist()
    pending = state.get("pending_approval") or {}
    return {
        "day": state.get("day"),
        "batch": state.get("batch", []),
        "slots_posted": state.get("slots_posted", 0),
        "posted_today": state.get("posted_today", {}),
        "pointer": state.get("pointer", 0),
        "queue_len": state.get("queue_len", 0),
        "now_ist": now.strftime("%H:%M"),
        "window": "unlimited daily posts | 90 min gap",
        "in_window": True,
        "prep_mode": False,
        "next_day_batch": state.get("next_day_batch", []),
        "prep_ready": state.get("prep_ready", []),
        "daily_limit": "unlimited",
        "posts_per_campaign_per_day": 1,
        "min_gap_minutes": MIN_POST_GAP_MIN,
        "pending_approval": (
            {
                "id": pending.get("id"),
                "campaign": pending.get("campaign"),
                "created_at": pending.get("created_at"),
                "approved": bool(pending.get("approved")),
            }
            if pending
            else None
        ),
        "failed_campaigns": state.get("failed_campaigns", {}),
        "last_post_at": state.get("last_post_at"),
    }


def _already_posted(state: dict, campaign: dict) -> bool:
    posted = {str(key).lower() for key in (state.get("posted_today") or {})}
    return _key(campaign) in posted or _brand(campaign).lower() in posted


def _failed(state: dict, campaign: dict) -> bool:
    failed = {str(key).lower() for key in (state.get("failed_campaigns") or {})}
    return _key(campaign) in failed or _brand(campaign).lower() in failed


def _next_campaign(state: dict, queue: list[dict]) -> dict | None:
    candidates = [
        campaign
        for campaign in queue
        if not _already_posted(state, campaign) and not _failed(state, campaign)
    ]
    if not candidates:
        return None
    try:
        start = int(state.get("pointer", 0) or 0) % len(queue)
    except (TypeError, ValueError):
        start = 0
    ordered = queue[start:] + queue[:start]
    for campaign in ordered:
        if campaign in candidates:
            state["pointer"] = (queue.index(campaign) + 1) % len(queue)
            return campaign
    return candidates[0]


def _record_failure(state: dict, campaign: dict, reason: str) -> None:
    key = _key(campaign)
    state.setdefault("failed_campaigns", {})[key] = {
        "brand": _brand(campaign),
        "reason": str(reason)[:300],
        "ts": _now_ist().isoformat(),
    }
    attempted = state.setdefault("attempted_today", [])
    if key not in attempted:
        attempted.append(key)


def _record_success(state: dict, campaign: dict, result: dict) -> dict:
    key = _key(campaign)
    saved = dict(result)
    saved["campaign_key"] = key
    saved["brand"] = _brand(campaign)
    state.setdefault("posted_today", {})[key] = saved
    state.setdefault("failed_campaigns", {}).pop(key, None)
    attempted = state.setdefault("attempted_today", [])
    if key not in attempted:
        attempted.append(key)
    state["last_post_at"] = _now_ist().isoformat()
    return saved


def _gap_elapsed(state: dict, now=None) -> bool:
    last = state.get("last_post_at")
    if not last:
        return True
    try:
        previous = datetime.fromisoformat(str(last).replace("Z", "+00:00"))
        if previous.tzinfo is None:
            previous = previous.replace(tzinfo=IST)
        current = now or _now_ist()
        return current >= previous + timedelta(minutes=MIN_POST_GAP_MIN)
    except (TypeError, ValueError):
        return True


def _gap_reason(state: dict) -> str:
    last = state.get("last_post_at")
    if not last:
        return ""
    try:
        previous = datetime.fromisoformat(str(last).replace("Z", "+00:00"))
        if previous.tzinfo is None:
            previous = previous.replace(tzinfo=IST)
        remaining = previous + timedelta(minutes=MIN_POST_GAP_MIN) - _now_ist()
        minutes = max(0, int(remaining.total_seconds() // 60) + 1)
        return f"agla post {minutes} min baad hoga (minimum 90 min gap)"
    except (TypeError, ValueError):
        return ""


def _ready_clip_for_campaign(campaign: dict) -> dict | None:
    import clip_pipeline

    brand = _brand(campaign).lower()
    join_url = str(campaign.get("join_url") or "")
    matches = []
    for clip in clip_pipeline.ready_clips(limit=None):
        if str(clip.get("campaign") or "").lower() != brand:
            continue
        if join_url and str(clip.get("join_url") or "") != join_url:
            continue
        matches.append(clip)
    return matches[-1] if matches else None


def _clip_still_ready(clip: dict) -> bool:
    import clip_pipeline

    return any(
        entry.get("campaign") == clip.get("campaign")
        and entry.get("video_id") == clip.get("video_id")
        and entry.get("status") == "ready_to_post"
        for entry in clip_pipeline._load_manifest()
    )


def _round_ready_ratio(queue: list[dict]) -> float:
    if not queue:
        return 0.0
    ready = sum(1 for campaign in queue if _ready_clip_for_campaign(campaign))
    return ready / len(queue)


def _owner_chat_id():
    candidates = [getattr(config, "CHAT_ID", "")]
    for path in (
        os.path.join(config.STATE_DIR, "chat_id"),
        os.path.join(config.STATE_DIR, "state.json"),
    ):
        try:
            if path.endswith(".json"):
                with open(path, encoding="utf-8") as handle:
                    candidates.append(json.load(handle).get("chat_id", ""))
            else:
                with open(path, encoding="utf-8") as handle:
                    candidates.append(handle.read().strip())
        except (OSError, ValueError, TypeError):
            continue
    for value in candidates:
        try:
            if value not in (None, ""):
                return int(value)
        except (TypeError, ValueError):
            continue
    return None


def _approval_text(approval: dict) -> str:
    clip = approval.get("clip") or {}
    campaign = approval.get("campaign_data") or {}
    quality_url = (
        clip.get("ppsy_url")
        or clip.get("quality_check_url")
        or campaign.get("join_url")
        or ""
    )
    lines = [
        "🎬 POST APPROVAL REQUIRED",
        f"🏷️ Campaign: {approval.get('campaign', '?')}",
        f"🎬 Video: {clip.get('title') or clip.get('video_id') or '?'}",
        "✅ Yes = post allowed | ❌ No = reason + improved remake",
        "Post owner approval ke bina kabhi nahi hoga.",
    ]
    if quality_url:
        lines.append(f"🔗 Campaign / PPSY quality check: {quality_url}")
    return "\n".join(lines)


def _approval_keyboard(approval: dict):
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup

    return InlineKeyboardMarkup(
        [[
            InlineKeyboardButton("✅ Yes", callback_data=f"clipapprove:{approval['id']}"),
            InlineKeyboardButton("❌ No", callback_data=f"clipreject:{approval['id']}"),
        ]]
    )


async def _send_approval_card(bot, approval: dict) -> bool:
    if approval.get("card_sent"):
        return True
    chat_id = _owner_chat_id()
    if not chat_id:
        return False
    text = _approval_text(approval)
    if bot is not None:
        try:
            await bot.send_message(
                chat_id=chat_id,
                text=text,
                reply_markup=_approval_keyboard(approval),
            )
            return True
        except Exception:
            pass
    try:
        import httpx

        token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
        if not token:
            return False
        keyboard = {
            "inline_keyboard": [[
                {"text": "✅ Yes", "callback_data": f"clipapprove:{approval['id']}"},
                {"text": "❌ No", "callback_data": f"clipreject:{approval['id']}"},
            ]]
        }
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                f"https://api.telegram.org/bot{token}/sendMessage",
                json={
                    "chat_id": chat_id,
                    "text": text,
                    "reply_markup": keyboard,
                },
            )
        return response.status_code == 200
    except Exception:
        return False


async def _send_text(bot, text: str, chat_id=None) -> bool:
    chat_id = chat_id or _owner_chat_id()
    if bot is not None and chat_id:
        try:
            await bot.send_message(chat_id=chat_id, text=text)
            return True
        except Exception:
            pass
    if chat_id:
        try:
            import router

            return router.send_lane("clips", text, fallback_chat=str(chat_id))
        except Exception:
            pass
    return False


async def _callback_reply(query, bot, text: str) -> None:
    if query is None:
        await _send_text(bot, text)
        return
    try:
        await query.answer()
    except Exception:
        pass
    message = getattr(query, "message", None)
    chat_id = getattr(message, "chat_id", None)
    if bot is not None and chat_id:
        try:
            await bot.send_message(chat_id=chat_id, text=text)
            return
        except Exception:
            pass
    if message is not None:
        try:
            await message.reply_text(text)
        except Exception:
            pass


def _new_approval(campaign: dict, clip: dict) -> dict:
    return {
        "id": f"clip-{uuid.uuid4().hex[:10]}",
        "campaign_key": _key(campaign),
        "campaign": _brand(campaign),
        "campaign_data": dict(campaign),
        "clip": dict(clip),
        "created_at": _now_ist().isoformat(),
        "card_sent": False,
        "approved": False,
    }


def _can_post(state: dict, campaign: dict) -> tuple[bool, str]:
    if not _available(campaign):
        return False, "campaign unavailable"
    if _already_posted(state, campaign):
        return False, "campaign already posted today"
    if not _gap_elapsed(state):
        return False, "gap"
    return True, ""


def _post_result(clip: dict, platforms: str, links: dict) -> dict:
    return {
        "posted": True,
        "platforms": platforms,
        "links": links,
        "join_url": clip.get("join_url", ""),
        "quality_check_url": clip.get("ppsy_url") or clip.get("quality_check_url") or clip.get("join_url", ""),
    }


async def _publish_clip(clip: dict, state: dict, campaign_data: dict | None = None) -> dict:
    campaign_data = campaign_data or {"brand": clip.get("campaign", "?"), "id": clip.get("campaign", "")}
    platforms = [str(p).lower() for p in (clip.get("platforms") or [])]
    ig_allowed = not platforms or any("instagram" in p or p in ("ig", "reels") for p in platforms)
    posted_ig = False
    try:
        import ig_poster

        posted_ig = await ig_poster.post_reel(clip)
    except Exception:
        posted_ig = False
    if posted_ig:
        state["pending_yt"] = {
            "brand": _brand(campaign_data),
            "campaign_key": _key(campaign_data),
            "campaign_data": dict(campaign_data),
            "clip": dict(clip),
            "at": (_now_ist() + timedelta(minutes=YT_STAGGER_MIN)).isoformat(),
            "retries": 0,
            "approved": True,
        }
        return _post_result(clip, "instagram", {"instagram": clip.get("last_link", "")})
    try:
        import yt_poster

        if await yt_poster.post_video(clip):
            if ig_allowed:
                state["pending_ig"] = {
                    "brand": _brand(campaign_data),
                    "campaign_key": _key(campaign_data),
                    "campaign_data": dict(campaign_data),
                    "clip": dict(clip),
                    "at": (_now_ist() + timedelta(minutes=MIN_POST_GAP_MIN)).isoformat(),
                    "retries": 0,
                    "approved": True,
                }
            return _post_result(clip, "youtube", {"youtube": clip.get("last_link", "")})
    except Exception:
        pass
    return {"posted": False, "reason": "dono platform dry-run/fail (DRY_RUN flags check karo)"}


async def _post_campaign_clip(
    brand: str,
    state: dict,
    bot=None,
    clip: dict | None = None,
    approved: bool = False,
    campaign_data: dict | None = None,
) -> dict:
    if not approved:
        return {"posted": False, "reason": "owner Yes/No approval required"}
    campaign_data = campaign_data or {"brand": brand, "id": brand}
    if clip is None:
        clip = _ready_clip_for_campaign(campaign_data)
    if not clip:
        return {"posted": False, "reason": "clip ready nahi tha"}
    if not _clip_still_ready(clip):
        return {"posted": False, "reason": "clip already posted ya remove ho chuka"}
    return await _publish_clip(clip, state, campaign_data)


async def _execute_approved(state: dict, pending: dict, bot=None) -> dict:
    campaign = pending.get("campaign_data") or {
        "id": pending.get("campaign_key"),
        "brand": pending.get("campaign"),
    }
    if state.get("pending_yt") or state.get("pending_ig"):
        return {"posted": False, "wait": True, "reason": "pehle staggered platform post complete hone do"}
    allowed, reason = _can_post(state, campaign)
    if not allowed:
        if reason == "gap":
            return {"posted": False, "wait": True, "reason": _gap_reason(state)}
        state["pending_approval"] = None
        _record_failure(state, campaign, reason)
        return {"posted": False, "reason": reason}
    try:
        result = await _post_campaign_clip(
            pending.get("campaign", _brand(campaign)),
            state,
            bot,
            clip=pending.get("clip"),
            approved=True,
            campaign_data=campaign,
        )
    except Exception as exc:
        result = {"posted": False, "reason": f"{type(exc).__name__}: {str(exc)[:160]}"}
    if result.get("posted"):
        result = _record_success(state, campaign, result)
    else:
        _record_failure(state, campaign, result.get("reason", "post fail"))
    state["pending_approval"] = None
    return result


async def _flush_pending_yt(state: dict, errorbox) -> bool:
    pending = state.get("pending_yt")
    if not pending:
        return False
    if not pending.get("approved"):
        state["pending_yt"] = None
        errorbox.record_error(
            "posting_schedule",
            "unapproved staggered YT post drop kiya",
            heal="naya owner approval card bhejo",
        )
        return True
    now = _now_ist()
    try:
        due = datetime.fromisoformat(pending["at"])
        if due.tzinfo is None:
            due = due.replace(tzinfo=IST)
    except (KeyError, TypeError, ValueError):
        state["pending_yt"] = None
        return True
    if now < due or not _gap_elapsed(state, now):
        return False
    brand = pending.get("brand", "?")
    clip = pending.get("clip") or {}
    posted = False
    try:
        import yt_poster

        posted = await yt_poster.post_video(clip)
    except Exception:
        posted = False
    if posted:
        key = pending.get("campaign_key") or _key({"brand": brand})
        record = state.setdefault("posted_today", {}).setdefault(
            key, {"brand": brand, "platforms": "", "links": {}, "posted": True}
        )
        platforms = {p for p in str(record.get("platforms", "")).split("+") if p}
        platforms.add("youtube")
        record["platforms"] = "+".join(sorted(platforms))
        links = record.get("links") or {}
        links["youtube"] = clip.get("last_link", "")
        record["links"] = links
        record["quality_check_url"] = clip.get("ppsy_url") or clip.get("quality_check_url") or clip.get("join_url", "")
        state["last_post_at"] = now.isoformat()
        state["pending_yt"] = None
        errorbox.record_event(
            "schedule_stagger", "posting_schedule",
            f"YT staggered post done: {brand} (IG ke {YT_STAGGER_MIN} min baad)",
        )
        return True
    retries = int(pending.get("retries", 0)) + 1
    if retries >= YT_RETRY_MAX:
        errorbox.record_error(
            "posting_schedule",
            f"staggered YT drop: {brand} — {YT_RETRY_MAX} retries fail",
            heal="agle approved post ka fresh try hoga",
        )
        state["pending_yt"] = None
        return True
    pending["retries"] = retries
    pending["at"] = (now + timedelta(minutes=10)).isoformat()
    return True


async def _flush_pending_ig(state: dict, errorbox) -> bool:
    pending = state.get("pending_ig")
    if not pending:
        return False
    if not pending.get("approved"):
        state["pending_ig"] = None
        errorbox.record_error(
            "posting_schedule",
            "unapproved staggered IG post drop kiya",
            heal="naya owner approval card bhejo",
        )
        return True
    now = _now_ist()
    try:
        due = datetime.fromisoformat(pending["at"])
        if due.tzinfo is None:
            due = due.replace(tzinfo=IST)
    except (KeyError, TypeError, ValueError):
        state["pending_ig"] = None
        return True
    if now < due or not _gap_elapsed(state, now):
        return False
    brand = pending.get("brand", "?")
    clip = pending.get("clip") or {}
    posted = False
    try:
        import ig_poster

        posted = await ig_poster.post_reel(clip)
    except Exception:
        posted = False
    if posted:
        key = pending.get("campaign_key") or _key({"brand": brand})
        record = state.setdefault("posted_today", {}).setdefault(
            key, {"brand": brand, "platforms": "", "links": {}, "posted": True}
        )
        platforms = {p for p in str(record.get("platforms", "")).split("+") if p}
        platforms.add("instagram")
        record["platforms"] = "+".join(sorted(platforms))
        links = record.get("links") or {}
        links["instagram"] = clip.get("last_link", "")
        record["links"] = links
        record["quality_check_url"] = clip.get("ppsy_url") or clip.get("quality_check_url") or clip.get("join_url", "")
        state["last_post_at"] = now.isoformat()
        state["pending_ig"] = None
        errorbox.record_event(
            "schedule_stagger", "posting_schedule",
            f"IG retry done: {brand} (YouTube fallback ke baad)",
        )
        return True
    retries = int(pending.get("retries", 0)) + 1
    if retries >= IG_RETRY_MAX:
        errorbox.record_error(
            "posting_schedule",
            f"IG retry drop: {brand} — {IG_RETRY_MAX} retries fail",
            heal="agle approved post ka fresh try hoga",
        )
        state["pending_ig"] = None
        return True
    pending["retries"] = retries
    pending["at"] = (now + timedelta(minutes=10)).isoformat()
    return True


def _reject_approval(state: dict, pending: dict) -> dict:
    import clip_pipeline

    campaign = pending.get("campaign_data") or {
        "id": pending.get("campaign_key"),
        "brand": pending.get("campaign"),
    }
    clip = pending.get("clip") or {}
    reason = "Owner ne post approval deny kiya"
    options = [
        "1. Remake with improved quality — frame/glitch check + re-encode",
        "2. Delete old clip and auto-start remake",
    ]
    deleted = clip_pipeline.reject_clip(
        pending.get("campaign", _brand(campaign)),
        clip.get("video_id", ""),
        reason,
    )
    key = _key(campaign)
    state.setdefault("remake_queue", []).append({
        "campaign_key": key,
        "brand": _brand(campaign),
        "campaign_data": dict(campaign),
        "video_id": clip.get("video_id", ""),
        "reason": reason,
        "options": options,
        "improved": True,
        "attempts": 0,
        "not_before": _now_ist().isoformat(),
    })
    state.setdefault("failed_campaigns", {})[key] = {
        "brand": _brand(campaign),
        "reason": reason,
        "options": options,
        "ts": _now_ist().isoformat(),
    }
    state.setdefault("approval_history", []).append({
        "id": pending.get("id"),
        "campaign_key": key,
        "decision": "rejected",
        "reason": reason,
        "ts": _now_ist().isoformat(),
    })
    state["pending_approval"] = None
    message = (
        f"❌ POST REJECTED — {_brand(campaign)}\n"
        f"Reason: {reason}\n"
        f"Options:\n" + "\n".join(options) + "\n"
        + ("Old clip delete ho gaya; auto-remake queue me hai." if deleted else "Old clip already missing; auto-remake queue me hai.")
    )
    return {
        "handled": True,
        "rejected": True,
        "reason": reason,
        "options": options,
        "deleted": deleted,
        "remake_queued": True,
        "message": message,
    }


async def _process_remake_queue(state: dict, errorbox) -> bool:
    queue = state.get("remake_queue") or []
    if not queue:
        return False
    item = queue[0]
    now = _now_ist()
    try:
        if now < datetime.fromisoformat(item.get("not_before", now.isoformat())):
            return False
    except (TypeError, ValueError):
        pass
    import clip_pipeline

    try:
        result = clip_pipeline.run_once(
            max_clips=1,
            preferred_brand=item.get("brand", ""),
            improved=True,
        )
    except Exception as exc:
        result = {"made": 0, "reason": f"{type(exc).__name__}: {str(exc)[:160]}"}
        campaign = item.get("campaign_data") or {"brand": item.get("brand", "?")}
        _record_failure(state, campaign, result["reason"])
    item["attempts"] = int(item.get("attempts", 0) or 0) + 1
    if result.get("made"):
        queue.pop(0)
        state.setdefault("failed_campaigns", {}).pop(item.get("campaign_key", ""), None)
        errorbox.record_event(
            "schedule_remake", "posting_schedule",
            f"improved clip ready: {item.get('brand', '?')}",
        )
        return True
    item["not_before"] = (now + timedelta(minutes=10)).isoformat()
    if item["attempts"] >= 3:
        queue.pop(0)
        campaign = item.get("campaign_data") or {"brand": item.get("brand", "?")}
        _record_failure(state, campaign, "improved remake 3 attempts me fail")
    return True


async def handle_callback(
    action: str,
    approval_id: str,
    query=None,
    bot=None,
    owner_verified: bool = False,
) -> dict:
    if not owner_verified:
        await _callback_reply(query, bot, "🔒 Sirf owner approval kar sakta hai")
        return {"handled": False, "reason": "owner verification required"}
    state = _load()
    pending = state.get("pending_approval") or {}
    if not pending or pending.get("id") != approval_id:
        await _callback_reply(query, bot, "❌ Ye approval expired ya already handle ho chuka")
        return {"handled": False, "reason": "approval not found"}
    if action == "clipreject":
        result = _reject_approval(state, pending)
        _save(state)
        committed = await instant_commit(force=True)
        if not committed:
            await _callback_reply(query, bot, "❌ Rejection state sync fail; manual check ke baad dobara remake queue verify karo.")
            return {**result, "state_committed": False}
        await _callback_reply(query, bot, result["message"])
        return {**result, "state_committed": True}
    if action != "clipapprove":
        await _callback_reply(query, bot, "❌ Unknown approval action")
        return {"handled": False, "reason": "unknown action"}
    pending["approved"] = True
    pending["approved_at"] = _now_ist().isoformat()
    _save(state)
    if not await instant_commit(force=True):
        await _callback_reply(query, bot, "❌ Approval state save fail; post nahi hua. Dobara Yes dabo.")
        return {"handled": False, "reason": "state commit failed"}
    result = await _execute_approved(state, pending, bot)
    _save(state)
    committed = await instant_commit(force=True)
    if result.get("wait"):
        message = f"✅ Approval save ho gaya. {result.get('reason') or _gap_reason(state)}; phir auto-post hoga."
    elif result.get("posted"):
        message = _post_success_text(result)
        if not committed:
            message += "\n⚠️ Post live hai, lekin state sync fail; agli run mein sync retry hoga."
        await _send_text(bot, message)
    else:
        message = f"❌ Post fail: {result.get('reason', '?')}\nFailed list me campaign add ho gaya."
    await _callback_reply(query, bot, message)
    return {"handled": True, "state_committed": committed, **result}


def _post_success_text(result: dict) -> str:
    lines = [
        "✅ APPROVED POST LIVE",
        f"🏷️ Campaign: {result.get('brand', '?')}",
        f"📱 Platforms: {result.get('platforms', '?')}",
    ]
    for platform, link in (result.get("links") or {}).items():
        if link:
            lines.append(f"🔗 {platform.upper()} post: {link}")
    quality_url = result.get("quality_check_url") or result.get("join_url") or ""
    if quality_url:
        lines.append(f"🔗 PPSY / quality check + campaign availability: {quality_url}")
    availability = "pending_quality_check" if quality_url else "n/a"
    lines.append(f"📊 Campaign availability: {availability} (ledger update)")
    return "\n".join(lines)


async def _prep_next_day(state: dict, queue: list[dict], errorbox) -> None:
    try:
        import clip_pipeline

        pointer = state.get("pointer", 0) % max(len(queue), 1)
        next_batch = [queue[(pointer + i) % len(queue)] for i in range(min(BATCH_SIZE, len(queue)))]
        ready = {m.get("campaign", "").lower() for m in clip_pipeline.ready_clips(limit=50)}
        made = 0
        for camp in next_batch:
            brand = _brand(camp)
            if brand.lower() in ready:
                continue
            result = clip_pipeline.run_once(max_clips=1, preferred_brand=brand)
            if result.get("made"):
                made += 1
                ready.add(brand.lower())
                errorbox.record_event("schedule_prep", "posting_schedule", f"kal ke liye clip ready: {brand}")
            if made >= 2:
                break
        state["next_day_batch"] = [_brand(c) for c in next_batch]
        state["prep_ready"] = sorted(ready)
    except Exception as exc:
        try:
            errorbox.record_error(
                "posting_schedule",
                f"prep fail: {type(exc).__name__}: {str(exc)[:100]}",
                heal="agle tick pe dobara",
            )
        except Exception:
            pass


async def tick(bot=None) -> dict:
    import errorbox

    queue = _queue()
    state = _load()
    if state.get("day") != _today_key():
        _new_day(state, queue)
        _save(state)
        await instant_commit()
    changed = False
    if state.get("pending_yt"):
        changed = await _flush_pending_yt(state, errorbox) or changed
    if state.get("pending_ig"):
        changed = await _flush_pending_ig(state, errorbox) or changed
    if changed:
        _save(state)
        await instant_commit()
    if state.get("pending_yt") or state.get("pending_ig"):
        return {"action": "wait", "reason": "staggered platform post pending"}
    if await _process_remake_queue(state, errorbox):
        changed = True
    if changed:
        _save(state)
        await instant_commit()
    pending = state.get("pending_approval")
    if pending:
        if pending.get("approved"):
            result = await _execute_approved(state, pending, bot)
            _save(state)
            await instant_commit(force=True)
            if result.get("wait"):
                return {"action": "wait", "reason": result.get("reason", _gap_reason(state))}
            if result.get("posted"):
                await _send_text(bot, _post_success_text(result))
            return {"action": "post" if result.get("posted") else "post_fail", **result}
        if not pending.get("card_sent"):
            if not await instant_commit(force=True):
                return {
                    "action": "approval_pending",
                    "campaign": pending.get("campaign"),
                    "approval_id": pending.get("id"),
                    "reason": "state commit fail; approval card nahi bheja",
                }
            pending["card_sent"] = await _send_approval_card(bot, pending)
            _save(state)
            await instant_commit()
        return {
            "action": "approval_pending",
            "campaign": pending.get("campaign"),
            "approval_id": pending.get("id"),
        }
    if not queue:
        return {"action": "idle", "reason": "koi campaign joined nahi"}
    if not _gap_elapsed(state):
        return {"action": "wait", "reason": _gap_reason(state)}
    selection_changed = False
    generation_attempted = False
    while True:
        campaign = _next_campaign(state, queue)
        if not campaign:
            if selection_changed:
                _save(state)
                await instant_commit()
            return {"action": "idle", "reason": "aaj ke saare campaigns post ya failed list me hain"}
        if not _available(campaign):
            _record_failure(state, campaign, "campaign unavailable")
            selection_changed = True
            _save(state)
            continue
        try:
            clip = _ready_clip_for_campaign(campaign)
            if not clip:
                if generation_attempted:
                    if selection_changed:
                        _save(state)
                        await instant_commit()
                    return {"action": "wait", "reason": "is tick mein ek clip generation attempt ho chuka; agle tick mein agla campaign"}
                generation_attempted = True
                import clip_pipeline

                made = clip_pipeline.run_once(max_clips=1, preferred_brand=_brand(campaign))
                if not made.get("made"):
                    _record_failure(state, campaign, "clip ready nahi tha")
                    selection_changed = True
                    _save(state)
                    continue
                clip = _ready_clip_for_campaign(campaign)
                if not clip:
                    _record_failure(state, campaign, "clip bana par manifest me nahi mila")
                    selection_changed = True
                    _save(state)
                    continue
        except Exception as exc:
            reason = f"{type(exc).__name__}: {str(exc)[:160]}"
            _record_failure(state, campaign, reason)
            selection_changed = True
            _save(state)
            continue
        if selection_changed:
            await instant_commit()
        approval = _new_approval(campaign, clip)
        state["pending_approval"] = approval
        _save(state)
        if not await instant_commit(force=True):
            return {
                "action": "approval_pending",
                "campaign": _brand(campaign),
                "approval_id": approval["id"],
                "reason": "state commit fail; approval card nahi bheja",
            }
        approval["card_sent"] = await _send_approval_card(bot, approval)
        _save(state)
        await instant_commit()
        return {
            "action": "approval_requested" if approval["card_sent"] else "approval_pending",
            "campaign": _brand(campaign),
            "approval_id": approval["id"],
            "ready_ratio": _round_ready_ratio(queue),
        }

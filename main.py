import asyncio
import html
import json
import logging
import os
import re
import sys
import time
import uuid

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

import agent_scheduler
import config
import state_store
from agents.article import ArticleAgent
from agents.social import SocialPostAgent
from approvals import ApprovalQueue, Proposal
from jobs import load_jobs
from settings import Settings
import executors
import works

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

approval_queue = ApprovalQueue()
settings = Settings()
agents_by_name: dict = {}
application: Application | None = None


def chat_id_path() -> str:
    return os.path.join(config.STATE_DIR, "chat_id")


def load_chat_id():
    if config.CHAT_ID:
        try:
            return int(config.CHAT_ID)
        except ValueError:
            pass
    state = state_store.load()
    if state.get("chat_id"):
        return int(state["chat_id"])
    path = chat_id_path()
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as handle:
                value = handle.read().strip()
            if value:
                return int(value)
        except (OSError, ValueError):
            pass
    return None


def save_chat_id(chat_id: int) -> None:
    state = state_store.load()
    state["chat_id"] = chat_id
    state_store.save(state)
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(chat_id_path(), "w", encoding="utf-8") as handle:
            handle.write(str(chat_id))
    except OSError as exc:
        import errorbox

        errorbox.record_error("telegram", f"chat_id file save fail: {type(exc).__name__}: {str(exc)[:100]}")


CARD_LINE = "\u2501" * 26
task_counter = {"n": 0}
_UPD_LOCK = asyncio.Lock()
_LIVE_OFFSET = None


async def _updates_listener(application) -> None:
    """R293 CONTINUOUS LISTENER — 5-second-window hatado: poore cycle bhar me
    har 60s pe Telegram updates kheencho. /cliphere jaise commands ab max 1 min
    me process hote hain, 55-min ka wait nahi."""
    import errorbox

    global _LIVE_OFFSET
    while True:
        try:
            async with _UPD_LOCK:
                offset = state_store.max_update_offset(_LIVE_OFFSET, state_store.load().get("update_offset"))
                updates = await application.bot.get_updates(offset=offset, timeout=3)
                new_off = offset
                for update in updates:
                    try:
                        await process_update(update, application.bot)
                    except Exception as exc:
                        logging.exception("listener update %s fail", update.update_id)
                        errorbox.record_error("telegram", f"listener update fail: {type(exc).__name__}: {str(exc)[:100]}")
                    new_off = max(new_off or 0, update.update_id + 1)
                _LIVE_OFFSET = new_off
                if updates:
                    st = state_store.load()
                    st["update_offset"] = state_store.max_update_offset(st.get("update_offset"), new_off)
                    state_store.save(st)
        except Exception as exc:
            logging.warning("listener poll fail: %s", str(exc)[:80])
            await asyncio.sleep(15)
        await asyncio.sleep(60)
_trackers = {}


def _owner_chat_ids() -> set:
    owners = set()
    primary = load_chat_id()
    if primary is not None:
        try:
            owners.add(int(primary))
        except (TypeError, ValueError):
            pass
    state = state_store.load()
    if state.get("chat_id"):
        try:
            owners.add(int(state["chat_id"]))
        except (TypeError, ValueError):
            pass
    return owners


def _is_owner(update) -> bool:
    owners = _owner_chat_ids()
    if not owners:
        return False
    user = getattr(getattr(update, "effective_user", None), "id", None)
    if user is not None:
        try:
            if int(user) in owners:
                return True
        except (TypeError, ValueError):
            pass
    chat = getattr(update, "effective_chat", None)
    if chat is None or getattr(chat, "id", None) is None:
        return False
    try:
        return int(chat.id) in owners
    except (TypeError, ValueError):
        return False


def _is_owner_press(query) -> bool:
    user = getattr(query, "from_user", None)
    owners = _owner_chat_ids()
    if not owners:
        return False
    if user is None or getattr(user, "id", None) is None:
        return False
    try:
        if int(user.id) in owners:
            return True
    except (TypeError, ValueError):
        return False
    msg = getattr(query, "message", None)
    chat_id = getattr(getattr(msg, "chat", None), "id", None)
    if chat_id is not None:
        try:
            import router as router_mod

            for lane in router_mod.LANES:
                if int(chat_id) == int(router_mod.get_route(lane) or 0):
                    return True
        except Exception:
            pass
    return False


async def _reject_stranger(update) -> None:
    import errorbox

    chat = getattr(update, "effective_chat", None)
    who = chat.id if chat is not None and getattr(chat, "id", None) is not None else "?"
    errorbox.record_event(
        "security", "unauthorized_command", f"chat {who} ne admin command try kiya - reject"
    )
    try:
        if getattr(update, "message", None) is not None:
            await update.message.reply_text(
                "\U0001f512 Ye bot sirf apne owner ke commands sunta hai."
            )
    except Exception:
        pass


def _reject_stranger_button(query, bot=None) -> None:
    import errorbox

    who = getattr(getattr(query, "from_user", None), "id", "?")
    errorbox.record_event(
        "security", "unauthorized_button", f"user {who} ne approval button dabaya - reject"
    )


def _card_tag(job: str) -> str:
    return "\U0001f7e2 <b>ZERO-CLICK</b> \u2014 Yes dabao, publish automatic"


def _card_text(proposal) -> tuple[str, str]:
    task_counter["n"] += 1
    import errorbox

    tracker = errorbox.new_tracker()
    _trackers[proposal.id] = tracker
    body = proposal.body
    result_line = ""
    links_line = ""
    if "\n\nResult: " in body:
        body, rest = body.split("\n\nResult: ", 1)
        if "\n\n\U0001f517 PUBLISHED LINKS" in rest:
            result_line, links_rest = rest.split("\n\n\U0001f517 PUBLISHED LINKS", 1)
            links_line = "\U0001f517 PUBLISHED LINKS" + links_rest
        else:
            result_line = rest
        result_line = f"Result: {result_line}"
    if len(result_line) > 500:
        result_line = result_line[:500] + " ..."
    if len(body) > 3500:
        body = body[:3500] + "\n\n... (truncated)"
    if len(links_line) > 700:
        links_line = links_line[:700] + "\n... (baaki links truncate)"
    if proposal.requires_approval:
        if proposal.payload.get("last_resort"):
            status = (
                "\U0001f534 <b>ONLY YOU CAN APPROVE NOW</b> \u2014 Manager, Post "
                "Manager, CEO aur Council (teeno milke) sab fail ho gaye. "
                "Yes = publish, No = naya draft banega"
            )
        else:
            status = "\U0001f7e0 <b>APPROVAL CHAHIYE</b> \u2014 Yes = publish, No = naya draft banega"
    else:
        post_status = proposal.payload.get("post_status", "posted")
        if post_status == "failed":
            status = (
                "\u26a0\ufe0f <b>POST FAIL</b> \u2014 draft safe hai, agle run me "
                "dobara try hoga. Neeche Result me exact reason dekho"
            )
        elif post_status == "draft":
            status = "\U0001f4dd <b>DRAFT READY</b> \u2014 publish nahi hua, review ke liye queue me hai"
        else:
            status = "\u2705 <b>AUTO-POSTED</b> \u2014 content pipeline ne publish kiya, niche LIVE link hai"
    title = proposal.title if len(proposal.title) <= 200 else proposal.title[:200] + " ..."
    joined = "\n\n".join(part for part in (body, result_line, links_line) if part)
    prefix = (
        f"{CARD_LINE}\n\n"
        f"<b>\U0001f539 Task #{task_counter['n']} \u00b7 {html.escape(proposal.job.upper())}</b>\n"
        f"\U0001f194 {tracker}\n\n"
        f"{html.escape(title)}\n\n"
    )
    suffix = f"\n\n{status}\n\n{CARD_LINE}"
    budget = 4000 - len(prefix) - len(suffix)
    escaped = html.escape(joined)
    if len(escaped) > budget:
        escaped = escaped[: max(0, budget - 20)] + "\n... (truncated)"
        amp = escaped.rfind("&")
        if amp != -1 and ";" not in escaped[amp:]:
            escaped = escaped[:amp]
    text = prefix + escaped + suffix
    return text, status


async def _send_card(bot, target: int, text: str, reply_markup=None) -> tuple[bool, str]:
    if len(text) > 4090:
        text = text[:4000] + "\n\n... (card truncate)"
    try:
        await bot.send_message(chat_id=target, text=text, parse_mode="HTML", reply_markup=reply_markup)
        return True, ""
    except Exception as exc:
        try:
            await bot.send_message(chat_id=target, text=text, reply_markup=reply_markup)
            return True, f"plain-text fallback ({type(exc).__name__})"
        except Exception as exc2:
            return False, f"{type(exc).__name__}: {exc2}"


async def notify(proposal) -> None:
    import errorbox

    target = load_chat_id()
    if target is None:
        errorbox.record_error(
            "telegram_card",
            f"chat id registered nahi hai - proposal {proposal.id} queue me held, card kahin nahi gaya",
            heal="bot ko /start bhejo, agli run pe card aa jayega (/pending se list dekho)",
        )
        logging.warning("no chat registered yet; proposal %s held in queue", proposal.id)
        return
    bot = application.bot
    text, _ = _card_text(proposal)
    tracker = _trackers.get(proposal.id, "-")
    if not proposal.requires_approval:
        ok, detail = await _send_card(bot, target, text)
        errorbox.record_message(tracker, target, proposal.title, ok, detail)
        if not ok:
            errorbox.record_error("telegram_card", f"card send fail: {detail}")
            state_store.queue_resend(proposal.id)
        return
    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("\u2705 Yes", callback_data=f"approve:{proposal.id}"),
                InlineKeyboardButton("\u274c No", callback_data=f"reject:{proposal.id}"),
            ]
        ]
    )
    ok, detail = await _send_card(bot, target, text, reply_markup=keyboard)
    errorbox.record_message(tracker, target, proposal.title, ok, detail)
    if not ok:
        errorbox.record_error("telegram_card", f"approval card fail: {detail}")
        state_store.queue_resend(proposal.id)


async def route_here_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import router

        lane = (context.args[0] if context.args else "").strip().lower()
        if not lane:
            await update.message.reply_text(
                "Kaunsa lane? `/routehere posts` jaise likho.\nLanes: " + ", ".join(router.LANES),
                parse_mode="Markdown",
            )
            return
        if not router.set_route(lane, update.effective_chat.id, update.effective_chat.title or ""):
            await update.message.reply_text(f"❌ Lane '{lane}' nahi hai. Lanes: {', '.join(router.LANES)}")
            return
        try:
            import executors

            routes_path = os.path.join(config.STATE_DIR, "message_routes.json")
            if os.path.exists(routes_path):
                await executors.commit_site_file(
                    "state/message_routes.json", open(routes_path, encoding="utf-8").read()
                )
        except Exception as exc:
            logging.warning("routes instant commit fail: %s", exc)
        await update.message.reply_text(
            f"{router.LANE_LABELS[lane]}\n\n✅ AB SE YAHIN AAYEGA. Bind ho gaya (chat {update.effective_chat.id})."
        )
    except Exception as exc:
        logging.exception("routehere fail")
        import errorbox

        errorbox.record_error("router", f"routehere fail: {type(exc).__name__}: {str(exc)[:120]}")


async def route_off_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import router

        lane = (context.args[0] if context.args else "").strip().lower()
        if router.clear_route(lane):
            await update.message.reply_text(f"⬜ {lane} unbound — ab owner chat me jayega")
        else:
            await update.message.reply_text(f"❌ '{lane}' bind hi nahi tha ya lane galat. /routes se dekho")
    except Exception as exc:
        logging.exception("routeoff fail")


async def schedule_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import posting_schedule

        s = posting_schedule.current_status()
        posted = s.get("posted_today") or {}
        posted_txt = "\n".join(f"  ✅ {k} → {v.get('platforms', '?')}" for k, v in posted.items()) or "  (abhi koi nahi)"
        pending = s.get("pending_approval") or {}
        pending_txt = f"  {pending.get('campaign')} ({pending.get('id')})" if pending else "  (koi pending nahi)"
        failed = s.get("failed_campaigns") or {}
        failed_txt = "\n".join(f"  ❌ {v.get('brand', k)} — {v.get('reason', '?')}" for k, v in failed.items()) or "  (koi fail nahi)"
        await update.message.reply_text(
            "📅 POSTING SCHEDULE (unlimited daily posts)\n"
            "🔒 Owner Yes/No approval zaroori | 1 post/campaign/day | 90 min gap\n"
            f"🕐 Abhi: {s.get('now_ist')} IST\n"
            f"Posted:\n{posted_txt}\n"
            f"⏳ Approval:\n{pending_txt}\n"
            f"Failed:\n{failed_txt}\n"
            f"📚 Queue: {s.get('queue_len', 0)} campaigns | pointer: {s.get('pointer', 0)}"
        )
    except Exception as exc:
        logging.exception("schedule cmd fail")
        import errorbox

        errorbox.record_error("posting_schedule", f"schedule cmd fail: {type(exc).__name__}: {str(exc)[:120]}")


async def alarmoff_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import alarm

        arg = (context.args[0] if context.args else "").strip().lower()
        if arg:
            stopped = alarm.stop_alarm(alarm_id=arg, prefix=arg)
        else:
            stopped = alarm.stop_alarm()
        if alarm.active_alarms():
            listing = "\n".join(f"🚨 {aid}" for aid in alarm.active_alarms())
            await update.message.reply_text(f"⏰ Abhi bhi active alarms:\n{listing}\n\nBand karne ke liye: /alarmoff <id>")
        else:
            await update.message.reply_text(f"🔕 {stopped} alarm band. Aankhen shanti se band ho gayi.")
    except Exception as exc:
        logging.exception("alarmoff fail")
        import errorbox

        errorbox.record_error("alarm", f"alarmoff fail: {type(exc).__name__}: {str(exc)[:120]}")


async def routes_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import router

        await update.message.reply_text(router.routes_summary())
    except Exception as exc:
        logging.exception("routes fail")


async def clip_here_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        import campaign_radar as campaign_radar_mod

        chat = update.effective_chat
        campaign_radar_mod.set_clip_chat(chat.id, chat.title or chat.type or "")
        await update.message.reply_text(
            "🎬🎬🎬 CLIP FACTORY YAHIN SET 🎬🎬🎬\n\n"
            "Ab se clipping ka maal sirf yahan aayega:\n"
            "• Campaign digest (Yes/No buttons ke saath)\n"
            "• Join confirmations\n"
            "• Clip-posting updates\n\n"
            f"Chat ID: {chat.id}"
        )
        # R291f: /cliphere pe TURANT digest (force — cooldown bypass)
        rep = await campaign_radar_mod.run_once(bot=context.bot, chat_id=chat.id, force=True)
        await update.message.reply_text(
            f"📡 Radar run done: {rep.get('digest_sent', 0)} campaigns ka digest upar bheja"
            + ("" if rep.get("digest_sent") else " — naya campaign nahi mila, agle cycle me reminder")
        )
    except Exception as exc:
        logging.exception("cliphere fail")
        import errorbox

        errorbox.record_error("campaign_radar", f"cliphere fail: {type(exc).__name__}: {str(exc)[:120]}")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    try:
        if _owner_chat_ids() and not _is_owner(update):
            await _reject_stranger(update)
            return
        save_chat_id(update.effective_chat.id)
        await update.message.reply_text(
            "Bot live. Content research→post aur clipping chal rahe hain.\n"
            "Approval cards aur post success/fail alerts yahin aayenge.\n"
            "Commands:\n"
            "/addtopic <text> - add article topic\n"
            "/setinterval <job> <seconds> - change schedule\n"
            "/pending - list queued proposals\n"
            "/cliphere - clipping chat set karo\n"
            "/schedule - clipping schedule dekho\n"
            "/installskill <owner/repo@skill> - owner approval ke baad skill install+run"
        )
    except Exception as exc:
        logging.exception("/start fail")
        import errorbox

        errorbox.record_error("telegram", f"/start fail: {type(exc).__name__}: {str(exc)[:120]}", heal="chat_id save / reply fail - dobara /start bhejo")


async def pending(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        ids = approval_queue.pending_ids()
        if not ids:
            await update.message.reply_text("No pending proposals.")
            return
        lines = []
        for number, proposal_id in enumerate(ids, 1):
            proposal = approval_queue.get(proposal_id)
            if proposal is not None:
                lines.append(f"{number}. [{proposal.job.upper()}] {proposal.title}")
        await update.message.reply_text("\U0001f4dd Pending approvals:\n\n" + "\n\n".join(lines))
    except Exception as exc:
        logging.exception("/pending fail")
        import errorbox

        errorbox.record_error("telegram", f"/pending fail: {type(exc).__name__}: {str(exc)[:120]}", heal="queue check karo - dobara /pending bhejo")






async def addtopic(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        text = " ".join(context.args).strip()
        agent = agents_by_name.get("article")
        if not text or agent is None:
            await update.message.reply_text("Usage: /addtopic <article topic>")
            return
        agent.topics.append(text)
        settings.set("article", "topics", agent.topics)
        await update.message.reply_text(f"Topic added: {text}")
    except Exception as exc:
        logging.exception("/addtopic fail")
        import errorbox

        errorbox.record_error("article", f"/addtopic fail: {type(exc).__name__}: {str(exc)[:120]}", heal="overrides.json write fail ho sakta hai - dobara /addtopic bhejo")
        await update.message.reply_text("❌ Topic add fail hua - bomb ledger me likh diya, dobara try karo")


async def setinterval(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    if len(context.args) != 2:
        await update.message.reply_text("Usage: /setinterval <job> <seconds>")
        return
    name = context.args[0]
    try:
        seconds = int(context.args[1])
    except ValueError:
        await update.message.reply_text("Seconds must be a number.")
        return
    agent = agents_by_name.get(name)
    if agent is None or seconds < 60:
        await update.message.reply_text("Unknown job ya interval 60s se kam nahi ho sakta.")
        return
    try:
        agent.interval_seconds = seconds
        settings.set(name, "interval_seconds", seconds)
        await update.message.reply_text(f"{name} interval set to {seconds}s")
    except Exception as exc:
        logging.exception("/setinterval fail")
        import errorbox

        errorbox.record_error("settings", f"/setinterval fail ({name}): {type(exc).__name__}: {str(exc)[:120]}", heal="overrides.json write fail - dobara /setinterval bhejo")
        await update.message.reply_text("❌ Interval set fail hua - dobara try karo")


async def install_skill_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not _is_owner(update):
        await _reject_stranger(update)
        return
    if not context.args:
        await update.message.reply_text("Usage: /installskill <owner/repo@skill>")
        return
    target = context.args[0]
    if "@" not in target:
        await update.message.reply_text("Usage: /installskill <owner/repo@skill>")
        return
    source, skill = target.rsplit("@", 1)
    import skill_discovery

    result = await asyncio.to_thread(skill_discovery.install_and_run, source, skill, True)
    if result.get("ok"):
        await update.message.reply_text(f"✅ Skill installed+run: {target}")
    else:
        await update.message.reply_text(f"❌ Skill failed: {result.get('reason')}\nCleanup: {result.get('cleanup', {})}")


async def regenerate_after_reject(old) -> None:
    agent = agents_by_name.get(old.job)
    if agent is None or not hasattr(agent, "propose"):
        return
    try:
        proposals = await agent.propose()
    except Exception as exc:
        logging.exception("regenerate failed for %s", old.job)
        import errorbox

        errorbox.record_error(
            old.job, f"regenerate after reject fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="agle run me dobara draft banega",
        )
        return
    for proposal in proposals:
        try:
            proposal.id = f"{old.job}-re-{uuid.uuid4().hex[:8]}"
            if proposal.requires_approval:
                await approval_queue.submit(proposal)
                await notify(proposal)
                continue
            result = await approval_queue.auto_execute(proposal)
            from agents.base import result_status

            status = result_status(result)
            report = Proposal(
                id=f"{proposal.id}-auto",
                job=proposal.job,
                title=proposal.title,
                body=f"{proposal.summary()}\n\nResult: {result}",
                requires_approval=False,
                payload={"post_status": status},
            )
            if status in {"posted", "failed"}:
                await notify(report)
        except Exception as exc:
            import errorbox

            errorbox.record_error(
                old.job,
                f"regen notify/execute fail: {type(exc).__name__}: {str(exc)[:120]}",
                heal="agle run me dobara draft banega",
            )




async def resolve_and_reply(query, action: str, proposal_id: str, bot) -> None:
    if not _is_owner_press(query):
        _reject_stranger_button(query)
        try:
            await query.answer("\U0001f512 Sirf owner approve kar sakta hai", show_alert=False)
        except Exception:
            pass
        return
    import errorbox

    if action not in {"approve", "reject"}:
        errorbox.record_error("approvals", f"unknown button action: {action}")
        try:
            await query.answer("Invalid action", show_alert=False)
        except Exception:
            pass
        return

    errorbox.record_event("button", proposal_id, f"{action} dabaya gaya")
    try:
        old = approval_queue.get(proposal_id) if action == "reject" else None
        handled, message = await approval_queue.resolve(proposal_id, action == "approve")
        if action == "reject" and handled and old is not None:
            message = f"\U0001f504 No mila \u2014 naya draft bana raha hoon: {old.title}"
        await query.answer()
        if query.message is not None:
            try:
                await query.edit_message_reply_markup(reply_markup=None)
            except Exception:
                pass
            await bot.send_message(chat_id=query.message.chat_id, text=message)
        if action == "reject" and handled and old is not None:
            await regenerate_after_reject(old)
    except Exception as exc:
        errorbox.record_error(
            "telegram_button",
            f"resolve_and_reply fail: {type(exc).__name__}: {str(exc)[:150]}",
            heal="proposal queue me safe hai - /pending se dobara handle karo",
        )


def _campaign_markup_after_press(markup, callback_data: str, retry_ids=None):
    if markup is None:
        return None
    if callback_data.startswith("crskip:"):
        rows = [
            row
            for row in markup.inline_keyboard
            if not any(button.callback_data == callback_data for button in row)
        ]
        markup = InlineKeyboardMarkup(rows) if rows else None
    import campaign_radar

    return campaign_radar.refresh_keyboard(markup, retry_ids=retry_ids)


async def _clip_approval_callback(query, bot) -> None:
    if not _is_owner_press(query):
        _reject_stranger_button(query)
        try:
            await query.answer("🔒 Sirf owner approval kar sakta hai", show_alert=False)
        except Exception:
            pass
        return
    import posting_schedule

    action, approval_id = query.data.split(":", 1)
    await posting_schedule.handle_callback(
        action,
        approval_id,
        query=query,
        bot=bot,
        owner_verified=True,
    )


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    try:
        action, target_id = query.data.split(":", 1)
    except Exception:
        logging.exception("button press fail")
        return
    if action in ("crjoin", "crskip"):
        if not _is_owner_press(query):
            _reject_stranger_button(query)
            try:
                await query.answer("\U0001f512 Sirf owner select kar sakta hai", show_alert=False)
            except Exception:
                pass
            return
        import campaign_radar as campaign_radar_mod

        try:
            reply, join_committed = await campaign_radar_mod.handle_button_with_commit(
                target_id, action == "crjoin"
            )
            join_commit_failed = not join_committed
            try:
                await query.answer()
            except Exception:
                pass
            if query.message is not None:
                try:
                    remaining = _campaign_markup_after_press(
                        query.message.reply_markup,
                        query.data,
                        retry_ids={target_id} if join_commit_failed else None,
                    )
                    await query.edit_message_reply_markup(reply_markup=remaining)
                except Exception:
                    pass
                await context.bot.send_message(chat_id=query.message.chat_id, text=reply)
        except Exception as exc:
            logging.exception("campaign button fail")
            import errorbox

            errorbox.record_error(
                "campaign_radar",
                f"button fail ({action}): {type(exc).__name__}: {str(exc)[:120]}",
                heal="digest agli cycle me dobara aayega",
            )
        return
    if action in ("clipapprove", "clipreject"):
        await _clip_approval_callback(query, context.bot)
        return
    try:
        await resolve_and_reply(query, action, target_id, context.bot)
    except Exception as exc:
        logging.exception("button press fail")
        import errorbox

        errorbox.record_error(
            "approvals",
            f"button press fail ({query.data[:60]}): {type(exc).__name__}: {str(exc)[:120]}",
            heal="button dobara dabao - agli koshish me theek ho jayega",
        )
        try:
            await query.answer("❌ Fail hua - dobara try karo", show_alert=False)
        except Exception:
            pass


































async def _dispatch_command(update: Update, bot, text: str) -> None:
    from types import SimpleNamespace

    parts = text.split()
    if not parts:
        return
    cmd = parts[0].split("@", 1)[0].lower()
    handlers = {
        "/start": start,
        "/cliphere": clip_here_cmd,
        "/pending": pending,
        "/addtopic": addtopic,
        "/setinterval": setinterval,
        "/routehere": route_here_cmd,
        "/routeoff": route_off_cmd,
        "/routes": routes_cmd,
        "/alarmoff": alarmoff_cmd,
        "/schedule": schedule_cmd,
        "/installskill": install_skill_cmd,
    }
    handler = handlers.get(cmd)
    if handler is None:
        return
    try:
        await handler(update, SimpleNamespace(args=parts[1:], bot=bot))
    except Exception as exc:
        logging.exception("command %s fail (run-once)", cmd)
        import errorbox

        errorbox.record_error("telegram_cmd", f"/{cmd} fail (run-once): {type(exc).__name__}: {str(exc)[:120]}")


STRANGER_MSG_CAP = 10


def _stranger_allow(update) -> bool:
    chat = getattr(update, "effective_chat", None)
    if chat is None or getattr(chat, "id", None) is None:
        return False
    state = state_store.load()
    today = time.strftime("%Y-%m-%d", time.gmtime())
    entry = (
        state.setdefault("stranger_msgs", {})
        .setdefault(str(chat.id), {"date": today, "n": 0})
    )
    if entry.get("date") != today:
        entry.update({"date": today, "n": 0})
    if int(entry.get("n", 0)) >= STRANGER_MSG_CAP:
        state_store.save(state)
        import errorbox

        errorbox.record_event(
            "security", "stranger_rate_limited", f"chat {chat.id} ne aaj ka {STRANGER_MSG_CAP}-msg cap khatam kiya"
        )
        return False
    entry["n"] = int(entry.get("n", 0)) + 1
    state_store.save(state)
    return True


async def process_update(update: Update, bot) -> None:
    if update.callback_query:
        query = update.callback_query
        try:
            action, proposal_id = query.data.split(":", 1)
        except (ValueError, AttributeError):
            import errorbox

            errorbox.record_error(
                "approvals",
                f"malformed callback data: {str(query.data)[:80]}",
                heal="button dobara dabao ya naya card maango (/pending)",
            )
            return
        if action in ("crjoin", "crskip"):
            from types import SimpleNamespace

            await on_button(update, SimpleNamespace(bot=bot))
            return
        if action in ("clipapprove", "clipreject"):
            await _clip_approval_callback(query, bot)
            return
        await resolve_and_reply(query, action, proposal_id, bot)
        return
    if update.effective_message is not None and update.effective_message.text:
        text = update.effective_message.text
        if text.startswith("/"):
            await _dispatch_command(update, bot, text)


def build_agents(jobs: dict) -> list:
    agents: list = []
    article_cfg = jobs.get("article", {})
    if article_cfg.get("enabled"):
        agents.append(
            ArticleAgent(
                approval_queue,
                notify,
                article_cfg.get("interval_seconds", 21600),
                article_cfg.get("topics", ["AI tools for passive income"]),
            )
        )
    social_cfg = jobs.get("social", {})
    if social_cfg.get("enabled"):
        agents.append(
            SocialPostAgent(
                approval_queue,
                notify,
                social_cfg.get("interval_seconds", 14400),
            )
        )
    for agent in agents:
        override_interval = settings.get(agent.name, "interval_seconds")
        if isinstance(override_interval, int) and override_interval >= 60:
            agent.interval_seconds = override_interval
        override_topics = settings.get(agent.name, "topics")
        if isinstance(override_topics, list) and override_topics and hasattr(agent, "topics"):
            agent.topics = override_topics
    return agents


def register_agents(agents: list) -> None:
    for agent in agents:
        agents_by_name[agent.name] = agent
        if hasattr(agent, "work_executor"):
            approval_queue.register_executor(agent.work.name, agent.work_executor)
        else:
            approval_queue.register_executor(agent.name, agent.execute)


def _save_cycle_state(state: dict, consumed_resend: list) -> None:
    fresh = state_store.load()
    for key in (
        "heartbeat", "last_run", "retry_after", "last_commit", "pending",
    ):
        if key in state:
            fresh[key] = state[key]
    fresh["update_offset"] = state_store.max_update_offset(fresh.get("update_offset"), state.get("update_offset"))
    if consumed_resend:
        used = set(consumed_resend)
        fresh["resend_cards"] = [
            pid for pid in fresh.get("resend_cards", []) if pid not in used
        ]
    state_store.save(fresh)


def _content_changed(path: str, content: str) -> bool:
    """R241b: same-content commits skip - 422-retry churn (48 PUT/file/cycle) khatam.
    R245: volatile lines (Updated: HH:MM timestamps) strip karke compare - warna
    manager reports har cycle me 'nayi' lagti thi aur 20x PUT/file hote the (55-min killer)."""
    import hashlib

    normalized = re.sub(
        r"Updated: \d{1,2}:\d{2}(:\d{2})?(\s*IST)?",
        "Updated: <t>",
        str(content),
    )
    normalized = re.sub(
        r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?",
        "<t>",
        normalized,
    )
    cache_path = os.path.join(config.STATE_DIR, "commit_cache.json")
    digest = hashlib.sha256(f"{path}:{normalized}".encode()).hexdigest()
    try:
        with open(cache_path, encoding="utf-8") as handle:
            cache = json.load(handle)
    except (OSError, ValueError):
        cache = {}
    if cache.get(path) == digest:
        return False
    cache[path] = digest
    try:
        with open(cache_path, "w", encoding="utf-8") as handle:
            json.dump(cache, handle)
    except OSError:
        pass
    return True


async def run_once() -> None:
    global application
    import errorbox

    try:
        application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
        await application.initialize()
        executors.set_bot(lambda: application.bot)
        task_counter["n"] = 0
        asyncio.get_event_loop().create_task(_updates_listener(application))
    except Exception as exc:
        logging.exception("telegram init fail")
        errorbox.record_error("runs", f"telegram init fail: {type(exc).__name__}: {str(exc)[:120]}", heal="token/network check karo - agli run auto-retry")
        state_store.load()
        raise

    state = state_store.load()
    try:
        agents = build_agents(load_jobs(config.JOBS_FILE)) + works.build_work_agents(
            approval_queue, notify
        )
        register_agents(agents)
    except Exception as exc:
        logging.exception("agents build fail")
        errorbox.record_error("runs", f"agents build fail: {type(exc).__name__}: {str(exc)[:120]}", heal="jobs.json / works.py check karo - agli run auto-retry")
        agents = []

    state["heartbeat"] = time.time()
    active_jobs = {agent.name for agent in agents}
    for data in state.get("pending", []):
        if data.get("job") not in active_jobs:
            continue
        try:
            proposal = Proposal.from_dict(data)
        except (KeyError, TypeError):
            continue
        if approval_queue.get(proposal.id) is None:
            try:
                await approval_queue.submit(proposal)
            except Exception as exc:
                logging.exception("pending proposal resubmit fail")
                errorbox.record_error("approvals", f"pending resubmit fail ({data.get('job', '?') if isinstance(data, dict) else '?'}): {type(exc).__name__}: {str(exc)[:100]}")

    bot = application.bot
    global _LIVE_OFFSET
    offset = state_store.max_update_offset(_LIVE_OFFSET, state.get("update_offset"))
    try:
        async with _UPD_LOCK:
            updates = await bot.get_updates(offset=offset, timeout=5)
    except Exception as exc:
        logging.warning("get_updates network fail (%s) — is cycle approvals skip, agli run me retry", exc)
        import errorbox

        errorbox.record_error("telegram", f"get_updates fail: {exc} - is cycle approvals skip", heal="agle run me auto-retry")
        updates = []
    for update in updates:
        try:
            await process_update(update, bot)
        except Exception as exc:
            logging.exception("failed to process update %s", update.update_id)
            errorbox.record_error("telegram", f"update {update.update_id} process fail: {type(exc).__name__}: {str(exc)[:120]}")
        offset = max(offset or 0, update.update_id + 1)

    resend_ids = state.pop("resend_cards", [])
    if resend_ids and load_chat_id() is not None:
        for pid in resend_ids:
            prop = approval_queue.get(pid)
            if prop is None:
                continue
            try:
                await notify(prop)
                errorbox.record_event("card_resend", prop.job, f"{prop.title[:80]} - pichla card fail tha, dobara bheja")
            except Exception as exc:
                logging.exception("resend card fail: %s", pid)
                errorbox.record_error("approvals", f"resend card fail ({prop.job}): {type(exc).__name__}: {str(exc)[:100]}", heal="agli cycle dobara bhejegi")

    try:
        import cr_radar as cr_radar_mod

        await cr_radar_mod.run_once()
    except Exception as exc:
        logging.exception("cr radar fail")
        errorbox.record_error("cr_radar", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        import campaign_radar as campaign_radar_mod

        await campaign_radar_mod.run_once(bot=bot, chat_id=load_chat_id())
    except Exception as exc:
        logging.exception("campaign radar fail")
        errorbox.record_error("campaign_radar", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        import source_capture as source_capture_mod

        await source_capture_mod.run_once()
    except Exception as exc:
        logging.exception("source capture fail")
        errorbox.record_error("source_capture", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        import clip_pipeline

        clip_result = clip_pipeline.run_once(max_clips=1)
        if clip_result.get("made"):
            errorbox.record_event("clip_cycle", "clip_pipeline", f"{clip_result['made']} clip bana, targets {clip_result['targets']}")
    except Exception as exc:
        logging.exception("clip pipeline fail")
        errorbox.record_error("clip_pipeline", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
        try:
            import clip_team

            asyncio.get_running_loop().create_task(
                clip_team.team_solve(f"clip pipeline {type(exc).__name__}", {}, {"video_id": ""})
            )
        except Exception:
            pass
    try:
        import alarm as alarm_mod

        rang = await alarm_mod.tick(bot=application.bot if application else None)
        if rang:
            errorbox.record_event("alarm_ring", "alarm", f"{rang} alarm ring hue")
    except Exception as exc:
        logging.exception("alarm tick fail")
        errorbox.record_error("alarm", f"tick fail: {type(exc).__name__}: {str(exc)[:100]}")
    try:
        import posting_schedule

        sched = await posting_schedule.tick(bot=application.bot if application else None)
        if sched.get("action") == "post":
            errorbox.record_event("schedule_tick", "posting_schedule", str(sched)[:120])
    except Exception as exc:
        logging.exception("posting schedule tick fail")
        errorbox.record_error("posting_schedule", f"tick fail: {type(exc).__name__}: {str(exc)[:100]}")
    try:
        import ig_poster

        last_ig = state.get("last_ig_verify", 0) or 0
        if not os.environ.get("IG_ACCESS_TOKEN"):
            errorbox.record_event("ig_verify_skip", "ig_poster", "IG_ACCESS_TOKEN env khali — secret naam check karo (exact: IG_ACCESS_TOKEN)")
        elif time.time() - last_ig > 12 * 3600:
            rep = await ig_poster.verify()
            state["last_ig_verify"] = time.time() if rep.get("ok") else time.time() - 11.5 * 3600
            if rep.get("ok") and ig_poster.dry_run():
                await ig_poster.dry_run_report()
    except Exception as exc:
        logging.exception("ig poster fail")
        errorbox.record_error("ig_poster", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        import yt_poster

        last_yt = state.get("last_yt_verify", 0) or 0
        if not os.environ.get("YT_REFRESH_TOKEN"):
            errorbox.record_event("yt_verify_skip", "yt_poster", "YT_REFRESH_TOKEN env khali — secret naam check karo (exact: YT_REFRESH_TOKEN)")
        elif time.time() - last_yt > 12 * 3600:
            rep = await yt_poster.verify()
            state["last_yt_verify"] = time.time() if rep.get("ok") else time.time() - 11.5 * 3600
            if rep.get("ok") and yt_poster.dry_run():
                await yt_poster.dry_run_report()
    except Exception as exc:
        logging.exception("yt poster fail")
        errorbox.record_error("yt_poster", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")

    last_run = state.get("last_run", {})
    if not isinstance(last_run, dict):
        last_run = {}
    retry_after = state.get("retry_after", {})
    if not isinstance(retry_after, dict):
        retry_after = {}
    state["last_run"] = last_run
    state["retry_after"] = retry_after
    now = time.time()
    agents = sorted(
        agents,
        key=lambda a: agent_scheduler.overdue_seconds(a.name, a.interval_seconds, last_run, now),
        reverse=True,
    )
    due_agent_count = 0
    cycle_deadline = time.monotonic() + int(os.getenv("BOT_CYCLE_BUDGET_SEC", "1500"))
    skipped_agents = 0
    for index, agent in enumerate(agents):
        if not agent_scheduler.is_due(agent.name, agent.interval_seconds, last_run, retry_after, now):
            continue
        if time.monotonic() > cycle_deadline:
            skipped_agents = sum(
                1
                for a in agents[index:]
                if agent_scheduler.is_due(a.name, a.interval_seconds, last_run, retry_after, now)
            )
            errorbox.record_event(
                "runs",
                f"cycle budget khatam ({os.getenv('BOT_CYCLE_BUDGET_SEC', '1500')}s) — {skipped_agents} due agents agli cycle me (overdue-order pehle chale)",
            )
            break
        due_agent_count += 1
        tick_deadline_left = cycle_deadline - time.monotonic()
        if tick_deadline_left <= 0:
            errorbox.record_event(
                "runs",
                f"cycle budget khatam ({os.getenv('BOT_CYCLE_BUDGET_SEC', '1500')}s) — {agent.name} agli cycle me",
            )
            break
        try:
            await asyncio.wait_for(
                agent.tick(),
                timeout=min(tick_deadline_left, int(os.getenv("BOT_TICK_BUDGET_SEC", "420"))),
            )
            last_run[agent.name] = time.time()
            agent_scheduler.clear_timeout(retry_after, agent.name)
            state_store.record_tick(agent.name)
        except asyncio.TimeoutError:
            retry_at = agent_scheduler.defer_timeout(retry_after, agent.name, agent.interval_seconds, time.time())
            errorbox.record_event(
                "runs",
                f"tick budget se kata ({os.getenv('BOT_TICK_BUDGET_SEC', '420')}s): {agent.name} — {max(0, int(retry_at - time.time()))}s retry backoff",
            )
        except Exception as exc:
            logging.exception("agent %s tick failed", agent.name)
            errorbox.record_error(
                agent.name, f"tick crashed: {type(exc).__name__}: {str(exc)[:150]}",
                heal="agle run me auto-retry hoga",
            )
        state["last_run"] = last_run
        state["retry_after"] = retry_after
        try:
            _save_cycle_state(state, resend_ids)
        except Exception as exc:
            logging.exception("mid-run state save fail")
            errorbox.record_error("state", f"mid-run state save fail: {type(exc).__name__}: {str(exc)[:120]}")
        if due_agent_count % 8 == 0:
            try:
                import json as json_mod
                await executors.commit_site_file(
                    "state/state.json", json_mod.dumps(state_store.load(), indent=2)
                )
            except Exception as exc:
                logging.exception("mid-run state commit fail for %s", agent.name)
                errorbox.record_error("pages", f"mid-run state commit fail: {type(exc).__name__}: {str(exc)[:120]}")
    state["last_commit"] = os.getenv("GITHUB_SHA", state.get("last_commit"))

    state["update_offset"] = state_store.max_update_offset(offset, _LIVE_OFFSET, state_store.load().get("update_offset"))
    state["pending"] = [
        proposal.to_dict()
        for proposal in (approval_queue.get(pid) for pid in approval_queue.pending_ids())
        if proposal is not None
    ]
    try:
        _save_cycle_state(state, resend_ids)
    except Exception as exc:
        logging.exception("state save fail")
        errorbox.record_error("state", f"state save fail: {type(exc).__name__}: {str(exc)[:120]}", heal="state.json corrupt/corrupt lock - agli run pe load repair karega")
    if os.path.exists(settings.path):
        try:
            with open(settings.path, encoding="utf-8") as handle:
                overrides_content = handle.read()
            if _content_changed("state/overrides.json", overrides_content):
                await executors.commit_site_file("state/overrides.json", overrides_content)
        except Exception as exc:
            logging.exception("overrides commit fail")
            errorbox.record_error("pages", f"overrides commit fail: {type(exc).__name__}: {str(exc)[:120]}")
    _save_cycle_state(state, resend_ids)
    try:
        flushed = await executors.flush_pending_state()
        if flushed:
            errorbox.record_event("state_flush", "cycle_end", f"{flushed} state files flush (R251 throttle)")
    except Exception as exc:
        logging.exception("pending state flush fail")
        errorbox.record_error("pages", f"flush fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        await application.shutdown()
    except Exception as exc:
        logging.exception("telegram shutdown fail")
        errorbox.record_error("telegram", f"shutdown fail: {type(exc).__name__}: {str(exc)[:100]}")






async def post_init(application: Application) -> None:
    import errorbox

    executors.set_bot(lambda: application.bot)
    try:
        jobs = load_jobs(config.JOBS_FILE)
        agents = build_agents(jobs) + works.build_work_agents(approval_queue, notify)
        register_agents(agents)
    except Exception as exc:
        logging.exception("post_init agents build fail")
        errorbox.record_error("runs", f"post_init agents build fail: {type(exc).__name__}: {str(exc)[:120]}", heal="jobs.json / works.py check karo")
        return
    for agent in agents:
        application.create_task(agent.start())


def main() -> None:
    global application
    if "--cr-radar" in sys.argv:
        import cr_radar as cr_radar_mod

        result = asyncio.run(cr_radar_mod.run_once())
        print(f"cr radar: fetched={result['fetched']} count={result.get('count', 0)} new={result.get('new', 0)}")
        for line in result.get("top", []):
            print(f"  {line}")
        return
    if "--campaign-radar" in sys.argv:
        import campaign_radar as campaign_radar_mod

        for line in result.get("top", []):
            print(f"  {line}")
        return
    if "--source-capture" in sys.argv:
        import source_capture as source_capture_mod

        result = asyncio.run(source_capture_mod.run_once())
        print(f"source capture: sources={result['sources']} new_videos={result['new_videos']} kind={result['per_kind']}")
        for vid in source_capture_mod.ready_videos(3):
            print(f"  ready: {vid['campaign']} | {vid['title']} | {vid['url']}")
        return
    if "--make-clip" in sys.argv:
        import clip_pipeline

        result = clip_pipeline.run_once(max_clips=1)
        print(f"clip pipeline: targets={result['targets']} made={result['made']}")
        for d in result.get("details", []):
            print(f"  made: {d}")
        for m in clip_pipeline.ready_clips(3):
            print(f"  ready: [{m['campaign']}] {m['out']}")
        return
    if not config.TELEGRAM_BOT_TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN is not set. Copy .env.example to .env and fill it.")
    if "--run-once" in sys.argv:
        asyncio.run(run_once())
        return
    application = (
        Application.builder()
        .token(config.TELEGRAM_BOT_TOKEN)
        .post_init(post_init)
        .build()
    )
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("cliphere", clip_here_cmd))
    application.add_handler(CommandHandler("routehere", route_here_cmd))
    application.add_handler(CommandHandler("routeoff", route_off_cmd))
    application.add_handler(CommandHandler("routes", routes_cmd))
    application.add_handler(CommandHandler("alarmoff", alarmoff_cmd))
    application.add_handler(CommandHandler("schedule", schedule_cmd))
    application.add_handler(CommandHandler("pending", pending))
    application.add_handler(CommandHandler("addtopic", addtopic))
    application.add_handler(CommandHandler("setinterval", setinterval))
    application.add_handler(CommandHandler("installskill", install_skill_cmd))
    application.add_handler(CallbackQueryHandler(on_button))
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        main()
    else:
        while True:
            try:
                main()
            except KeyboardInterrupt:
                logging.info("manual stop - exit")
                break
            except Exception as exc:
                logging.exception("main crash: %s - 60s me khud restart hoga", type(exc).__name__)
                time.sleep(60)

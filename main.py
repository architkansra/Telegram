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

import config
import state_store
from agents.article import ArticleAgent
from agents.report import DailyReportAgent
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
                offset = _LIVE_OFFSET
                if offset is None:
                    offset = state_store.load().get("update_offset")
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
                    st["update_offset"] = new_off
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
            status = "\u2705 <b>AUTO-POSTED</b> \u2014 manager chain ne approve kiya, niche LIVE link hai"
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
        batch = "\n".join(f"  {i+1}. {b}" for i, b in enumerate(s.get("batch", []))) or "  (khali)"
        mode = "🟢 POSTING WINDOW" if s.get("in_window") else "🌙 PREP MODE (7 PM ke baad next-day clips)"
        posted = s.get("posted_today") or {}
        posted_txt = "\n".join(f"  ✅ {k} → {v.get('platforms', '?')}" for k, v in posted.items()) or "  (abhi koi nahi)"
        await update.message.reply_text(
            "📅 POSTING SCHEDULE (3-7 PM IST, 4 slots)\n"
            f"🕐 Abhi: {s.get('now_ist')} IST — {mode}\n"
            f"🎯 Aaj ka batch:\n{batch}\n"
            f"✅ Slots done: {s.get('slots_posted', 0)}/4\n"
            f"Posted:\n{posted_txt}\n"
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
            "Bot live. Agents are running 24/7.\n"
            "You will get proposals here with Yes/No buttons.\n"
            "Commands:\n"
            "/jobs - active jobs and schedules\n"
            "/addtopic <text> - add article topic\n"
            "/setinterval <job> <seconds> - change schedule\n"
            "/pending - list queued proposals\n"
            "/status - agent status\n"
            "/processaudit - research->posting process audit report\n"
            "/accountwatch - har account ka error/duplicate report\n"
            "/livemanager - live web se har post ka brain-verdict peek\n"
            "/suggestions - 4-brain council ka improvement/market/money suggestion report"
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


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        registered = ", ".join(sorted(approval_queue.pending_ids())) or "none"
        await update.message.reply_text(
            f"Queue running. Pending: {registered}\n"
            f"Repo: {config.GITHUB_REPO}\n"
            f"Branch: {config.GITHUB_BRANCH}"
        )
    except Exception as exc:
        logging.exception("/status fail")
        import errorbox

        errorbox.record_error("telegram", f"/status fail: {type(exc).__name__}: {str(exc)[:120]}")


async def jobs_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        lines = [f"{name}: every {agent.interval_seconds}s" for name, agent in agents_by_name.items()]
        await update.message.reply_text(
            "Active jobs:\n"
            + ("\n".join(lines) if lines else "none")
            + "\n\n/addtopic <text> - article topic add karo\n"
            "/setinterval <job> <seconds> - job ka schedule badlo"
        )
    except Exception as exc:
        logging.exception("/jobs fail")
        import errorbox

        errorbox.record_error("telegram", f"/jobs fail: {type(exc).__name__}: {str(exc)[:120]}")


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
            await notify(report)
        except Exception as exc:
            import errorbox

            errorbox.record_error(
                old.job,
                f"regen notify/execute fail: {type(exc).__name__}: {str(exc)[:120]}",
                heal="agle run me dobara draft banega",
            )


async def track_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    import errorbox

    try:
        state = state_store.load()
        agents = build_agents(load_jobs(config.JOBS_FILE)) + works.build_work_agents(
            approval_queue, notify
        )
        missed = errorbox.missed_works(state, agents)
        errs = errorbox.load_errors(10)
        msgs = errorbox.load_messages(25)
        lines = ["\U0001f4ca TRACK REPORT", ""]
        lines.append(f"\U0001f4a5 MISSED ({len(missed)}):")
        lines += [f"- {m}" for m in missed] or ["- koi nahi, sab on-time"]
        lines.append("")
        lines.append(f"\U0001f9a9 RECENT MESSAGES ({len(msgs)}):")
        for m in msgs[-15:]:
            mark = "\u2705" if m.get("ok") else ("\U0001f4dd" if m.get("type") in ("drafted", "button") else "\u274c")
            lines.append(f"{mark} [{m.get('id', '-')}] {m.get('title') or m.get('type')}: {m.get('detail', '')[:80]}")
        lines.append("")
        lines.append(f"\U0001f9a7 RECENT ERRORS ({len(errs)}):")
        lines += [f"- [{e['work']}] {e['detail'][:100]}" for e in errs[-8:]] or ["- koi error nahi"]
        await update.message.reply_text("\n".join(lines)[:4000])
    except Exception as exc:
        logging.exception("/track fail")
        errorbox.record_error("telegram", f"/track fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text("❌ Track report fail hua - bomb ledger me likh diya")


async def resolve_and_reply(query, action: str, proposal_id: str, bot) -> None:
    if not _is_owner_press(query):
        _reject_stranger_button(query)
        try:
            await query.answer("\U0001f512 Sirf owner approve kar sakta hai", show_alert=False)
        except Exception:
            pass
        return
    import errorbox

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


def _campaign_markup_after_press(markup, callback_data: str):
    if markup is None:
        return None
    rows = [
        row
        for row in markup.inline_keyboard
        if not any(button.callback_data == callback_data for button in row)
    ]
    return InlineKeyboardMarkup(rows) if rows else None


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
            reply = campaign_radar_mod.handle_button(target_id, action == "crjoin")
            if action == "crjoin":
                try:
                    await campaign_radar_mod.instant_commit()
                except Exception:
                    pass
            try:
                await query.answer()
            except Exception:
                pass
            if query.message is not None:
                try:
                    remaining = _campaign_markup_after_press(query.message.reply_markup, query.data)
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


async def master_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import master as master_mod

        await update.message.reply_text(master_mod.build_report()[:4000])
    except Exception as exc:
        import errorbox

        errorbox.record_error("master", f"/master fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text("❌ Master report fail hua - bomb ledger me likh diya")


async def reminders_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import reminder as reminder_mod

        await update.message.reply_text(reminder_mod.list_text()[:3900])
    except Exception as exc:
        import errorbox

        errorbox.record_error("reminder", f"/reminders fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text("❌ Reminder fail hua - bomb ledger me likh diya")


async def remind_add_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import reminder as reminder_mod

        title = " ".join(context.args).strip()
        if not title:
            await update.message.reply_text("Usage: /remind <kaam>  (jaise /remind Telegram channel DP set karo)")
            return
        item_id = reminder_mod.add_item(title)
        await update.message.reply_text(f"🔔 Reminder add hua (id: {item_id})\n24h baad se remind hota rahega. Done: /reminddone {item_id}")
    except Exception as exc:
        import errorbox

        errorbox.record_error("reminder", f"/remind fail: {type(exc).__name__}: {str(exc)[:120]}")


async def remind_done_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import reminder as reminder_mod

        query = " ".join(context.args).strip()
        if not query:
            await update.message.reply_text("Usage: /reminddone <id ya title ka kuch hissa>")
            return
        title = reminder_mod.done_item(query)
        if title:
            await update.message.reply_text(f"✅ Done: {title}")
        else:
            await update.message.reply_text("Item nahi mila - /reminders se list dekho")
    except Exception as exc:
        import errorbox

        errorbox.record_error("reminder", f"/reminddone fail: {type(exc).__name__}: {str(exc)[:120]}")


async def auditor_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import auditor as auditor_mod

        await update.message.reply_text(auditor_mod.telegram_text()[:4000])
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "auditor", f"/auditor fail: {type(exc).__name__}: {str(exc)[:120]}"
        )
        await update.message.reply_text(f"❌ Auditor fail hua: {type(exc).__name__} - bomb ledger me likh diya")


async def processaudit_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import audit_manager as audit_manager_mod

        path = os.path.join(config.STATE_DIR, "audit_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as handle:
                await update.message.reply_text(handle.read()[:4000])
        else:
            state = state_store.load()
            result = audit_manager_mod.run_process_audit(state)
            if result.get("path"):
                with open(result["path"], encoding="utf-8") as handle:
                    await update.message.reply_text(handle.read()[:4000])
            else:
                await update.message.reply_text("Process audit abhi fail hua - bomb ledger dekho.")
    except Exception as exc:
        import errorbox

        errorbox.record_error("audit_manager", f"/processaudit fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text(f"❌ Process audit fail hua: {type(exc).__name__}")


async def accountwatch_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import account_watcher as account_watcher_mod

        path = os.path.join(config.STATE_DIR, "account_watcher", f"{time.strftime('%Y-%m-%d')}.md")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as handle:
                await update.message.reply_text(handle.read()[:4000])
        else:
            state = state_store.load()
            result = await account_watcher_mod.run_account_watch(state)
            if result.get("path"):
                with open(result["path"], encoding="utf-8") as handle:
                    await update.message.reply_text(handle.read()[:4000])
            else:
                await update.message.reply_text("Account watcher abhi fail hua - bomb ledger dekho.")
    except Exception as exc:
        import errorbox

        errorbox.record_error("account_watcher", f"/accountwatch fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text(f"❌ Account watcher fail hua: {type(exc).__name__}")


async def livemanager_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import live_manager as live_manager_mod

        path = os.path.join(config.STATE_DIR, "live_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as handle:
                await update.message.reply_text(handle.read()[:4000])
        else:
            state = state_store.load()
            result = await live_manager_mod.run_live_peek(state)
            if result.get("path"):
                with open(result["path"], encoding="utf-8") as handle:
                    await update.message.reply_text(handle.read()[:4000])
            else:
                await update.message.reply_text("Live peek manager abhi fail hua - bomb ledger dekho.")
    except Exception as exc:
        import errorbox

        errorbox.record_error("live_manager", f"/livemanager fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text(f"❌ Live peek manager fail hua: {type(exc).__name__}")


async def suggestions_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import suggestion_manager as suggestion_manager_mod

        path = os.path.join(config.STATE_DIR, "suggestion_manager", f"{time.strftime('%Y-%m-%d')}.md")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as handle:
                await update.message.reply_text(handle.read()[:4000])
        else:
            state = state_store.load()
            result = await suggestion_manager_mod.run_suggestions(state)
            if result.get("path"):
                with open(result["path"], encoding="utf-8") as handle:
                    await update.message.reply_text(handle.read()[:4000])
            else:
                await update.message.reply_text("Suggestion council abhi down hai - bomb ledger dekho.")
    except Exception as exc:
        import errorbox

        errorbox.record_error("suggestion_manager", f"/suggestions fail: {type(exc).__name__}: {str(exc)[:120]}")
        await update.message.reply_text(f"❌ Suggestion manager fail hua: {type(exc).__name__}")


async def manager_cmd(update, context) -> None:

    if not _is_owner(update):
        await _reject_stranger(update)
        return
    try:
        import managers as managers_mod

        work = " ".join(context.args).strip().lower().replace(".md", "")
        if not work:
            await update.message.reply_text(managers_mod.summary_text(managers_mod.run_all())[:4000])
            return
        await update.message.reply_text(f"🧑‍💼 MANAGER: {work}\n\n" + managers_mod.report_text(work)[:3800])
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "managers", f"/manager fail: {type(exc).__name__}: {str(exc)[:120]}"
        )
        await update.message.reply_text(f"❌ Manager fail hua: {type(exc).__name__} - bomb ledger me likh diya")


async def _maybe_lead_magnet(update: Update, bot, text: str) -> None:
    """Lead magnet (R225, video-lesson): koi bhi DM me 'FREE'/'GUIDE' likhe
    to Zero-Cost AI Earning Guide ka pehla chapter bhejo. Sirf private chat,
    channel/group posts trigger nahi karte. 1 user = 1 delivery/48h."""
    import re as _re

    chat = update.effective_message.chat
    if getattr(chat, "type", "") != "private":
        return
    if not _re.search(r"\b(free|guide)\b", text.lower()):
        return
    import state_store
    import errorbox

    state = state_store.load()
    uid = str(update.effective_user.id) if update.effective_user else "?"
    leads = state.setdefault("lead_magnet_sent", {})
    import time as _time

    if _time.time() - leads.get(uid, 0) < 48 * 3600:
        return
    leads[uid] = _time.time()
    if len(leads) > 2000:
        cutoff = _time.time() - 30 * 24 * 3600
        for k in [k for k, v in leads.items() if v < cutoff][:500]:
            leads.pop(k, None)
    state_store.save(state)
    import pathlib

    gdir = pathlib.Path(__file__).parent / "products" / "zero-cost-ai-earning-guide"
    cheat = ""
    try:
        cp = gdir / "FREE_CHEATSHEET.md"
        if cp.exists():
            cheat = cp.read_text(encoding="utf-8")[:2000]
    except Exception as exc:
        errorbox.record_error("lead_magnet", f"cheatsheet read fail: {type(exc).__name__}")
    chapter = ""
    try:
        p = gdir / "GUIDE.md"
        if p.exists():
            chapter = p.read_text(encoding="utf-8")[:3600]
    except Exception as exc:
        errorbox.record_error("lead_magnet", f"guide read fail: {type(exc).__name__}")
    if not chapter:
        chapter = "Guide chapter abhi load nahi hua - thodi der me 'FREE' dobara bhejo."
    try:
        if cheat:
            await update.message.reply_text(
                "\U0001f39f Pehle ye 1-page cheatsheet (FREE):\n\n" + cheat
            )
        await update.message.reply_text(
            "\U0001f4d5 Zero-Cost AI Earning Guide - pehla chapter (FREE):\n\n" + chapter
        )
        if config.SHOP_LINK:
            await update.message.reply_text(
                "\U0001f4b0 Poori guide (26 fixes ka poora playbook) sirf \u20b999: " + config.SHOP_LINK
            )
        errorbox.record_event(
            "lead_magnet_dm", "telegram", f"free chapter bheja user {uid[:6]}*** (48h dedupe on)"
        )
    except Exception as exc:
        errorbox.record_error(
            "lead_magnet", f"DM fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="user dobara FREE likhega",
        )


async def _maybe_conversion(update: Update, bot, text: str) -> None:
    """Conversion loop (R226): DM me bought/kharid/paid bolne pe thank +
    screenshot proof maango. Proof = testimonial lane ka fuel (video #5 lesson)."""
    import re as _re

    chat = update.effective_message.chat
    if getattr(chat, "type", "") != "private":
        return
    if not _re.search(r"\b(bought|kharid|purchased|paid|khareed)\b", text.lower()):
        return
    import state_store
    import errorbox

    state = state_store.load()
    uid = str(update.effective_user.id) if update.effective_user else "?"
    state.setdefault("lead_bought", {})[uid] = time.time()
    if len(state["lead_bought"]) > 2000:
        for k in list(state["lead_bought"])[:500]:
            state["lead_bought"].pop(k, None)
    state_store.save(state)
    try:
        await update.message.reply_text(
            "\U0001f389 Bahut badhiya! Ek chhota sa favor: guide ka 1 line feedback + "
            "payment ka screenshot bhej do \u2014 channel pe (permission ke saath) proof banta hai, "
            "naye log trust karte hain. Shukriya!"
        )
        errorbox.record_event(
            "conversion_claim", "telegram", f"user {uid[:6]}*** ne kharidna claim kiya - proof manga"
        )
    except Exception as exc:
        errorbox.record_error("conversion", f"reply fail: {type(exc).__name__}: {str(exc)[:100]}")


async def _maybe_shop(update: Update, bot, text: str) -> None:
    """Telegram Stars auto-shop (R235): private DM me buy/shop/price/kharidna
    bolne pe XTR invoice bhejo. Pay hote hi _deliver_bundle automatic files
    bhejti hai - Gumroad jaisa koi external account nahi, sab in-Telegram."""
    import re as _re

    if config.SHOP_STARS <= 0:
        return
    chat = update.effective_message.chat
    if getattr(chat, "type", "") != "private":
        return
    if not _re.search(r"\b(buy|shop|price)\b|kharidna|kitne ka|kitne mein", text.lower()):
        return
    from telegram import LabeledPrice

    try:
        await bot.send_invoice(
            chat_id=chat.id,
            title="Zero-Cost AI Earning System - Full Bundle",
            description=(
                "GUIDE + Cheatsheet + 30-Day Checklist + Template Pack "
                "+ Brain Setup Guide - 5 files, instant delivery"
            ),
            payload="hatmaster_bundle_v1",
            currency="XTR",
            prices=[LabeledPrice("Full bundle", config.SHOP_STARS)],
        )
        import errorbox

        uid = str(update.effective_user.id) if update.effective_user else "?"
        errorbox.record_event("shop_invoice", "telegram", f"XTR invoice {config.SHOP_STARS} stars -> {uid[:6]}***")
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "shop",
            f"invoice fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="bot admin rights / payments support check karo",
        )


async def _deliver_bundle(update: Update, bot, msg) -> None:
    """R235: successful_payment hote hi 5 product files instant deliver.
    Buyer mark + sale event - conversion followup aur proof lane inhi se."""
    import pathlib
    import state_store
    import errorbox

    uid = str(update.effective_user.id) if update.effective_user else "?"
    state = state_store.load()
    state.setdefault("stars_buyers", {})[uid] = time.time()
    state.setdefault("lead_bought", {})[uid] = time.time()
    state_store.save(state)
    gdir = pathlib.Path(__file__).parent / "products" / "zero-cost-ai-earning-guide"
    files = [
        ("GUIDE.md", "\U0001f4d8 The full playbook"),
        ("FREE_CHEATSHEET.md", "\U0001f4cb 1-page cheatsheet"),
        ("30-DAY_CHECKLIST.md", "\U0001f4c5 Day-by-day roadmap"),
        ("TEMPLATE_PACK.md", "\U0001f9f0 10 copy-paste prompts"),
        ("BRAIN_SETUP_GUIDE.md", "\U0001f9e0 20+ free AI brains setup"),
    ]
    sent = 0
    try:
        await msg.reply_text(
            "\U0001f389 Payment mil gaya - shukriya! Yeh rahe tumhare 5 files "
            "(instant delivery, koi wait nahi):"
        )
    except Exception:
        pass
    for fname, caption in files:
        path = gdir / fname
        if not path.exists():
            continue
        try:
            with path.open("rb") as fh:
                await bot.send_document(chat_id=update.effective_chat.id, document=fh, caption=caption)
            sent += 1
        except Exception as exc:
            errorbox.record_error("shop_delivery", f"{fname} send fail: {type(exc).__name__}: {str(exc)[:80]}")
    if sent:
        try:
            await bot.send_message(
                chat_id=update.effective_chat.id,
                text=(
                    "\u2705 Sab delivered! Ek chhota favor - 1 line feedback bhej do, "
                    "yahi proof naye buyers ko trust deta hai. Koi sawal ho to yahin pucho. \u2728"
                ),
            )
        except Exception:
            pass
    errorbox.record_event(
        "star_sale", "telegram", f"bundle delivered: {sent}/5 files -> {uid[:6]}***"
    )


async def _sync_shop_link(bot) -> None:
    """Video-#2 marketing lesson (R228 audit): 'Link channel description me hai'
    SHOP_LINK set hone pe channel description me dukaan ka link ek baar lagao.
    One-time (state flag); admin 'change info' right na ho to error log, retry nahi."""
    if not config.SHOP_LINK or not config.TELEGRAM_CHANNEL_ID:
        return
    import state_store
    import errorbox

    state = state_store.load()
    if state.get("shop_link_synced"):
        return
    channel = config.TELEGRAM_CHANNEL_ID
    if not channel.startswith("-"):
        channel = f"@{channel}" if not channel.isdigit() else channel
    try:
        chat = await bot.get_chat(channel)
        desc = chat.description or ""
        if config.SHOP_LINK in desc:
            state["shop_link_synced"] = True
            state_store.save(state)
            return
        new_desc = (desc.rstrip() + "\n\n\U0001f6d2 \u20b999 Guide \u2014 Zero-Cost AI Earning "
                    "System: " + config.SHOP_LINK)[:255]
        await bot.set_chat_description(chat_id=chat.id, description=new_desc)
        state["shop_link_synced"] = True
        state_store.save(state)
        errorbox.record_event("shop_link_synced", "telegram", "channel description me dukaan link laga (one-time)")
    except Exception as exc:
        errorbox.record_error(
            "shop_link", f"description update fail: {type(exc).__name__}: {str(exc)[:120]}",
            heal="bot ko channel admin me 'Change Channel Info' right do - agle run me auto",
        )


async def _lead_followup(bot) -> None:
    """Email-funnel pattern (R226, video #2 lesson) DM version: jis user ko
    48h+ pehle free chapter mila, pitch nahi gayi, aur kharida nahi - usko
    ek hi baar \u20b999 pitch DM. Har run max 5 (flood-safe)."""
    import state_store
    import errorbox

    state = state_store.load()
    leads = state.get("lead_magnet_sent") or {}
    if not leads:
        return
    pitched = state.setdefault("lead_pitched", {})
    bought = state.get("lead_bought") or {}
    now = time.time()
    targets = [
        uid for uid, ts in leads.items()
        if 48 * 3600 < now - ts < 14 * 24 * 3600
        and uid not in pitched and uid not in bought and uid != "?"
    ][:5]
    if not targets:
        return
    pitch = (
        "\U0001f44b Guide ka pehla chapter padha? Poori guide me wo saare 26 fixes, "
        "free-brain setup aur hands-free system ka blueprint hai jo ye channel "
        "roz chalata hai. Aaj \u20b999 me: " + (config.SHOP_LINK or "(dukaan ka link jald)")
    )
    sent = 0
    for uid in targets:
        try:
            await bot.send_message(chat_id=int(uid), text=pitch)
            pitched[uid] = now
            sent += 1
            errorbox.record_event("lead_pitch", "telegram", f"48h followup pitch bheja user {uid[:6]}***")
        except Exception as exc:
            pitched[uid] = now  # fail pe bhi mark - har run retry flood nahi
            errorbox.record_error("lead_pitch", f"DM fail user {uid[:6]}***: {type(exc).__name__}: {str(exc)[:80]}")
    if sent:
        state_store.save(state)


async def _dispatch_command(update: Update, bot, text: str) -> None:
    from types import SimpleNamespace

    parts = text.split()
    if not parts:
        return
    cmd = parts[0].split("@", 1)[0].lower()
    handlers = {
        "/start": start,
        "/track": track_cmd,
        "/pending": pending,
        "/status": status,
        "/jobs": jobs_cmd,
        "/addtopic": addtopic,
        "/setinterval": setinterval,
        "/manager": manager_cmd,
        "/managers": manager_cmd,
        "/auditor": auditor_cmd,
        "/processaudit": processaudit_cmd,
        "/accountwatch": accountwatch_cmd,
        "/livemanager": livemanager_cmd,
        "/suggestions": suggestions_cmd,
        "/master": master_cmd,
        "/reminders": reminders_cmd,
        "/remind": remind_add_cmd,
        "/reminddone": remind_done_cmd,
        "/routehere": route_here_cmd,
        "/routeoff": route_off_cmd,
        "/alarmoff": alarmoff_cmd,
        "/schedule": schedule_cmd,
    }
    handler = handlers.get(cmd)
    if handler is None:
        return
    try:
        await handler(update, SimpleNamespace(args=parts[1:]))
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
        await resolve_and_reply(query, action, proposal_id, bot)
    if update.pre_checkout_query:
        try:
            await update.pre_checkout_query.answer(ok=True)
        except Exception:
            pass
        return
    elif update.effective_message is not None and getattr(update.effective_message, "successful_payment", None):
        await _deliver_bundle(update, bot, update.effective_message)
    elif update.effective_message is not None and update.effective_message.text:
        text = update.effective_message.text
        if text.startswith("/"):
            await _dispatch_command(update, bot, text)
        else:
            if not _is_owner(update) and not _stranger_allow(update):
                return
            await _maybe_lead_magnet(update, bot, text)
            await _maybe_conversion(update, bot, text)
            await _maybe_shop(update, bot, text)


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
    report_cfg = jobs.get("report", {})
    if report_cfg.get("enabled"):
        agents.append(
            DailyReportAgent(
                approval_queue,
                notify,
                report_cfg.get("interval_seconds", 3600),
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
        "heartbeat", "last_run", "last_commit", "update_offset",
        "pending", "pending_reminders", "last_master",
    ):
        if key in state:
            fresh[key] = state[key]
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

    try:
        errorbox.proactive_scan(state, agents)
    except Exception as exc:
        logging.exception("proactive scan fail")
        errorbox.record_error("errorbox", f"proactive_scan fail: {type(exc).__name__}: {str(exc)[:120]}")

    now_hb = time.time()
    last_hb = state.get("heartbeat", 0)
    if last_hb and now_hb - last_hb > 5400:
        errorbox.record_error(
            "runs",
            f"heartbeat gap {int((now_hb - last_hb) / 3600)}h - beech ke runs miss/cancel hue",
            heal="Actions queue/limits check karo",
        )
    state["heartbeat"] = now_hb
    errorbox.proactive_scan(state, agents)
    for data in state.get("pending", []):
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
    offset = _LIVE_OFFSET if _LIVE_OFFSET is not None else state.get("update_offset")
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

    reminders = state.setdefault("pending_reminders", {})
    now_ts = time.time()
    active_ids = set(approval_queue.pending_ids())
    for pid in approval_queue.pending_ids():
        prop = approval_queue.get(pid)
        if prop is None:
            continue
        info = reminders.get(pid)
        if not info:
            reminders[pid] = {"first_seen": now_ts, "reminded": False}
            continue
        if not info.get("stale_marked") and now_ts - info.get("first_seen", now_ts) > 48 * 3600:
            info["stale_marked"] = True
            errorbox.record_error(
                prop.job,
                f"proposal 48h+ se pending hai (stale): {prop.title[:80]}",
                heal="/pending se dekho - Yes/No dabao warna ye draft queue me hi rahega",
            )
        if not info.get("reminded") and now_ts - info.get("first_seen", now_ts) > 6 * 3600:
            info["reminded"] = True
            errorbox.record_event("reminder", prop.job, f"{prop.title[:80]} - 6h+ se Yes/No ka intezaar")
            try:
                import router as router_mod

                manual_chat = router_mod.get_route("manual")
            except Exception:
                manual_chat = None
            target = manual_chat or load_chat_id()
            if target is not None:
                try:
                    await bot.send_message(
                        chat_id=target,
                        text=("🧑‍🔧 MANUAL\n⏳ Yaad dilao: \"" + prop.title[:100] + "\" 6 ghante se "
                              "tumhare Yes/No ka intezaar kar raha hai. /pending se dekho."),
                    )
                except Exception as exc:
                    errorbox.record_error(
                        "approvals",
                        f"approval reminder nag send fail ({prop.title[:60]}): {type(exc).__name__}: {str(exc)[:100]}",
                        heal="Telegram API / chat_id check karo",
                    )
    for pid in list(reminders):
        if pid not in active_ids:
            del reminders[pid]

    try:
        await _lead_followup(bot)
    except Exception as exc:
        logging.exception("lead followup fail")
        errorbox.record_error("lead_pitch", f"followup lane crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        await _sync_shop_link(bot)
    except Exception as exc:
        logging.exception("shop link sync fail")
        errorbox.record_error("shop_link", f"sync crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
    try:
        import deal_radar as deal_radar_mod

        await deal_radar_mod.run_once()
    except Exception as exc:
        logging.exception("deal radar fail")
        errorbox.record_error("deal_radar", f"cycle crash: {type(exc).__name__}: {str(exc)[:100]}", heal="agle run me auto-retry")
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
        import asyncio as _asyncio

        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from scripts import evolve_skills as _evolve

        _asyncio.get_event_loop().create_task(_evolve.run())
    except Exception as exc:
        logging.exception("skill evolve fail")
        errorbox.record_error("skillopt", f"evolve tick fail: {type(exc).__name__}: {str(exc)[:100]}")
    try:
        import asyncio as _asyncio2

        import distill as _distill

        _asyncio2.get_event_loop().create_task(_distill.tick())
    except Exception as exc:
        logging.exception("distill tick fail")
        errorbox.record_error("distill", f"tick fail: {type(exc).__name__}: {str(exc)[:100]}")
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
    now = time.time()
    agents = sorted(
        agents,
        key=lambda a: (now - last_run.get(a.name, 0)) - a.interval_seconds,
        reverse=True,
    )
    due_agent_count = 0
    cycle_deadline = time.monotonic() + int(os.getenv("BOT_CYCLE_BUDGET_SEC", "1500"))
    skipped_agents = 0
    for agent in agents:
        if time.monotonic() > cycle_deadline:
            skipped_agents = sum(
                1
                for a in agents[agents.index(agent):]
                if now - last_run.get(a.name, 0) >= a.interval_seconds
            )
            errorbox.record_event(
                "runs",
                f"cycle budget khatam ({os.getenv('BOT_CYCLE_BUDGET_SEC', '1500')}s) — {skipped_agents} due agents agli cycle me (overdue-order pehle chale)",
            )
            break
        if now - last_run.get(agent.name, 0) < agent.interval_seconds:
            continue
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
            last_run[agent.name] = now
            state_store.record_tick(agent.name)
        except asyncio.TimeoutError:
            errorbox.record_event(
                "runs",
                f"tick budget se kata ({os.getenv('BOT_TICK_BUDGET_SEC', '420')}s): {agent.name} — agli cycle me wahi se continue",
            )
        except Exception as exc:
            logging.exception("agent %s tick failed", agent.name)
            errorbox.record_error(
                agent.name, f"tick crashed: {type(exc).__name__}: {str(exc)[:150]}",
                heal="agle run me auto-retry hoga",
            )
        state["last_run"] = last_run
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

    state["update_offset"] = max(offset or 0, _LIVE_OFFSET or 0)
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
    post_over_budget = time.monotonic() > cycle_deadline
    if post_over_budget:
        errorbox.record_event(
            "runs",
            f"post-loop budget se kata ({os.getenv('BOT_CYCLE_BUDGET_SEC', '1500')}s) — managers/audit/suggestions/master agli cycle me (state commits chalu rahenge)",
        )
    if not post_over_budget:
        try:
            import managers as managers_mod

            reports = managers_mod.run_all()
            for rep in reports:
                try:
                    with open(rep["path"], encoding="utf-8") as handle:
                        report_content = handle.read()
                    remote_path = os.path.join("state", "managers", f"{rep['work']}.md")
                    if not _content_changed(remote_path, report_content):
                        continue
                    await executors.commit_site_file(
                        rep["path"], report_content
                    )
                except Exception as exc:
                    logging.exception("manager report commit fail: %s", rep["work"])
                    errorbox.record_error(
                        "managers",
                        f"report commit fail {rep['work']}: {type(exc).__name__}: {str(exc)[:100]}",
                    )
        except Exception as exc:
            logging.exception("managers run fail")
            errorbox.record_error("managers", f"run_all fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        import main_audit as main_audit_mod

        if not post_over_budget:
            await main_audit_mod.run_all(state)
    except Exception as exc:
        logging.exception("main audit umbrella fail")
        errorbox.record_error("main_audit", f"umbrella fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        import main_audit as main_audit_mod

        if not post_over_budget:
            await main_audit_mod.run_suggestions_standalone(state)
    except Exception as exc:
        logging.exception("suggestion manager fail")
        errorbox.record_error("suggestion_manager", f"standalone run fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        import router as router_mod

        if router_mod.get_route("suggestions") is not None:
            recent_sugg = [m for m in errorbox.load_messages(30) if m.get("type") == "suggestion"]
            if recent_sugg:
                last = recent_sugg[-1]
                await bot.send_message(
                    chat_id=router_mod.get_route("suggestions"),
                    text=("💡 SUGGESTIONS\n" + f"🧠 {last.get('work', 'council')}: {last.get('detail', '')[:250]}"),
                )
                errorbox.record_event("suggestion_sent", "suggestions", "lane pe bheja")
    except Exception as exc:
        logging.exception("suggestions lane send fail")
    try:
        import reminder as reminder_mod

        digest = reminder_mod.run_scan()
        if digest:
            try:
                import router as router_mod

                manual_chat = router_mod.get_route("manual")
            except Exception:
                manual_chat = None
            target = manual_chat or load_chat_id()
            if target is not None:
                await bot.send_message(chat_id=target, text=("🧑‍🔧 MANUAL REMINDERS\n\n" + digest[:3800]))
        with open(reminder_mod.PENDING_PATH, encoding="utf-8") as handle:
            await executors.commit_site_file("state/pending_manual.json", handle.read())
        with open(reminder_mod.result_path(), encoding="utf-8") as handle:
            await executors.commit_site_file("state/reminders/latest.md", handle.read())
    except Exception as exc:
        logging.exception("reminder run fail")
        errorbox.record_error("reminder", f"run_scan fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        import master as master_mod

        if not post_over_budget:
            master_text = master_mod.run(state)
            if master_text:
                target = load_chat_id()
                if target is not None:
                    await bot.send_message(chat_id=target, text=master_text[:4000])
                state["last_master"] = time.time()
                for path in master_mod.daily_paths():
                    with open(path, encoding="utf-8") as handle:
                        await executors.commit_site_file(path, handle.read())
    except Exception as exc:
        logging.exception("master report fail")
        errorbox.record_error("master", f"master fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        errorbox.rebuild_daily_bomb_file()
    except Exception as exc:
        logging.exception("daily bomb tracker rebuild fail")
        errorbox.record_error("bombs", f"daily bomb file rebuild fail: {type(exc).__name__}: {str(exc)[:120]}")
    try:
        sale_events = await errorbox.check_earnings(state)
        if sale_events:
            try:
                import router as router_mod

                money_chat = router_mod.get_route("money")
            except Exception:
                money_chat = None
            target = money_chat or load_chat_id()
            if target is not None:
                await application.bot.send_message(
                    chat_id=target,
                    text=("🎉 SALE ALERT\n💰 MONEY TRACK\n"
                          + "\n".join(f"- {w}: {d}" for w, d in sale_events)),
                )
    except Exception as exc:
        logging.exception("earnings check fail")
        errorbox.record_error("earnings", f"check fail: {type(exc).__name__}: {str(exc)[:120]}")
    _save_cycle_state(state, resend_ids)
    for ledger_path in (errorbox.ERRORS_PATH, errorbox.MESSAGES_PATH):
        if os.path.exists(ledger_path):
            try:
                with open(ledger_path, encoding="utf-8") as handle:
                    await executors.commit_site_file(ledger_path, handle.read())
            except Exception as exc:
                logging.exception("ledger commit fail: %s", ledger_path)
                errorbox.record_error("pages", f"ledger commit fail {ledger_path}: {type(exc).__name__}: {str(exc)[:120]}")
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


async def _fire_drill_loop(agents: list, execute, summarize) -> list:
    import re as re_mod

    from agents.base import result_status

    import errorbox
    import state_store

    results = []
    state = state_store.load()
    done = set(state.get("firedrill_done", []))
    if done:
        state["firedrill_done"] = []
        state_store.save(state)
        done = set()
        errorbox.record_event("firedrill", "firedrill", "naya drill - firedrill_done reset, saare works fire honge")

    async def _commit_ledgers() -> None:
        import json as json_mod

        for ledger_path in (errorbox.ERRORS_PATH, errorbox.MESSAGES_PATH):
            if os.path.exists(ledger_path):
                try:
                    with open(ledger_path, encoding="utf-8") as handle:
                        content = handle.read()
                    await executors.commit_site_file(ledger_path, content)
                except Exception as exc:
                    errorbox.record_error(
                        "pages",
                        f"agent ledger commit fail ({ledger_path}): {type(exc).__name__}: {str(exc)[:100]}",
                    )
        try:
            await executors.commit_site_file(
                "state/state.json", json_mod.dumps(state, indent=2)
            )
        except Exception as exc:
            errorbox.record_error(
                "pages",
                f"state.json Pages commit fail: {type(exc).__name__}: {str(exc)[:100]} - data stale ho sakta hai",
            )

    def _mark_done(work: str) -> None:
        done.add(work)
        state["firedrill_done"] = sorted(done)
        try:
            state_store.save(state)
        except Exception as exc:
            errorbox.record_error("state", f"firedrill mark_done save fail: {type(exc).__name__}: {str(exc)[:100]}")

    for agent in agents:
        name = agent.name
        if name in done:
            continue
        try:
            proposals = await asyncio.wait_for(agent.propose(), timeout=300)
        except asyncio.TimeoutError:
            errorbox.record_error(
                name,
                "firedrill: propose 300s timeout - draft hi nahi bana",
                heal="brain slow/down - agli cycle auto-retry",
            )
            results.append((name, "no_draft", "propose timeout (300s)"))
            _mark_done(name)
            await _commit_ledgers()
            continue
        except Exception as exc:
            errorbox.record_error(name, f"firedrill propose crash: {type(exc).__name__}: {exc}")
            results.append((name, "crash", f"{type(exc).__name__}: {str(exc)[:120]}"))
            _mark_done(name)
            await _commit_ledgers()
            continue
        if not proposals:
            errorbox.record_error(
                name, "firedrill: draft nahi bana (propose khali)", heal="brain quota / keys check karo"
            )
            results.append((name, "no_draft", "propose khali - draft hi nahi bana"))
            _mark_done(name)
            await _commit_ledgers()
            continue
        for proposal in proposals:
            proposal.id = f"{name}-fd-{uuid.uuid4().hex[:6]}"
            errorbox.record_event("firedrill", name, f"draft ready: {proposal.title[:90]}")
            try:
                result = await asyncio.wait_for(execute(proposal), timeout=240)
            except asyncio.TimeoutError:
                result = "execution failed: timeout 240s"
            except Exception as exc:
                result = f"execution failed: {type(exc).__name__}: {exc}"
            status = result_status(result)
            errorbox.record_event("firedrill_result", name, f"{status}: {(result or '')[:140]}")
            results.append((name, status, (result or "")[:140]))
            links = re_mod.findall(r"https?://\S+", result or "")
            if links:
                try:
                    await errorbox.check_links(links)
                    await errorbox.verify_link_content(links, proposal.body)
                except Exception:
                    logging.exception("firedrill link check fail for %s", name)
        _mark_done(name)
        await _commit_ledgers()
    try:
        await summarize(results)
    except Exception:
        logging.exception("firedrill summary fail")
    return results


async def fire_drill() -> None:
    global application
    import errorbox

    try:
        application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
        await application.initialize()
        executors.set_bot(lambda: application.bot)
    except Exception as exc:
        logging.exception("firedrill telegram init fail")
        errorbox.record_error("runs", f"firedrill telegram init fail: {type(exc).__name__}: {str(exc)[:120]}", heal="token/network check karo - firedrill flag agli run pe dobara try karega")
        raise

    agents = build_agents(load_jobs(config.JOBS_FILE)) + works.build_work_agents(
        approval_queue, notify
    )
    register_agents(agents)

    async def summarize(results: list) -> None:
        marks = {
            "posted": "\u2705",
            "draft": "\U0001f4dd",
            "failed": "\u274c",
            "crash": "\U0001f4a5",
            "no_draft": "\U0001f6d1",
        }
        posted = sum(1 for _, status, _ in results if status == "posted")
        lines = ["\U0001f525 FIRE DRILL REPORT", ""]
        lines.append(
            f"Total: {len(results)} works \u00b7 posted: {posted} \u00b7 problem: {len(results) - posted}"
        )
        lines.append("")
        for name, status, detail in results:
            lines.append(f"{marks.get(status, '\u274c')} {name.upper()} \u2014 {status}: {detail[:110]}")
        try:
            errorbox.rebuild_daily_bomb_file()
        except Exception:
            logging.exception("daily bomb tracker rebuild fail (drill)")
        target = load_chat_id()
        if target is not None:
            try:
                await application.bot.send_message(chat_id=target, text="\n".join(lines)[:4000])
            except Exception as exc:
                errorbox.record_error(
                    "telegram_card", f"firedrill summary fail: {type(exc).__name__}: {exc}"
                )

    await _fire_drill_loop(agents, approval_queue.auto_execute, summarize)
    for ledger_path in (errorbox.ERRORS_PATH, errorbox.MESSAGES_PATH):
        if os.path.exists(ledger_path):
            try:
                with open(ledger_path, encoding="utf-8") as handle:
                    await executors.commit_site_file(ledger_path, handle.read())
            except Exception as exc:
                logging.exception("firedrill ledger commit fail: %s", ledger_path)
                errorbox.record_error(
                    "pages",
                    f"firedrill ledger commit fail ({ledger_path}): {type(exc).__name__}: {str(exc)[:100]}",
                )
    await application.shutdown()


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
    if "--changes" in sys.argv:
        import deal_radar as deal_radar_mod

        result = asyncio.run(deal_radar_mod.run_once())
        print(f"deal radar: checked {result['checked']}, changed {result['changed']}")
        return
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
        flag = os.path.join(config.STATE_DIR, "firedrill.flag")
        if os.path.exists(flag):
            try:
                os.remove(flag)
            except OSError:
                pass
            asyncio.run(fire_drill())
        else:
            asyncio.run(run_once())
        return
    if "--fire-drill" in sys.argv:
        asyncio.run(fire_drill())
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
    application.add_handler(CommandHandler("track", track_cmd))
    application.add_handler(CommandHandler("pending", pending))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("jobs", jobs_cmd))
    application.add_handler(CommandHandler("addtopic", addtopic))
    application.add_handler(CommandHandler("setinterval", setinterval))
    application.add_handler(CallbackQueryHandler(on_button))
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    while True:
        try:
            main()
        except KeyboardInterrupt:
            logging.info("manual stop - exit")
            break
        except Exception as exc:
            logging.exception("main crash: %s - 60s me khud restart hoga", type(exc).__name__)
            time.sleep(60)

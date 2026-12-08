import logging
import os

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

import config
from agents.article import ArticleAgent
from agents.report import DailyReportAgent
from agents.social import SocialPostAgent
from approvals import ApprovalQueue
from jobs import load_jobs
from settings import Settings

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
    path = chat_id_path()
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as handle:
            value = handle.read().strip()
        if value:
            return int(value)
    return None


def save_chat_id(chat_id: int) -> None:
    os.makedirs(config.STATE_DIR, exist_ok=True)
    with open(chat_id_path(), "w", encoding="utf-8") as handle:
        handle.write(str(chat_id))


async def notify(proposal) -> None:
    target = load_chat_id()
    if target is None:
        logging.warning("no chat registered yet; proposal %s held in queue", proposal.id)
        return
    bot = application.bot
    if not proposal.requires_approval:
        await bot.send_message(chat_id=target, text=proposal.summary())
        return
    keyboard = InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("Yes", callback_data=f"approve:{proposal.id}"),
                InlineKeyboardButton("No", callback_data=f"reject:{proposal.id}"),
            ]
        ]
    )
    await bot.send_message(chat_id=target, text=proposal.summary(), reply_markup=keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    save_chat_id(update.effective_chat.id)
    await update.message.reply_text(
        "Bot live. Agents are running 24/7.\n"
        "You will get proposals here with Yes/No buttons.\n"
        "Commands:\n"
        "/pending - list queued proposals\n"
        "/status - agent status"
    )


async def pending(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    ids = approval_queue.pending_ids()
    if not ids:
        await update.message.reply_text("No pending proposals.")
        return
    lines = []
    for proposal_id in ids:
        proposal = approval_queue.get(proposal_id)
        if proposal is not None:
            lines.append(f"[{proposal.job}] {proposal.title}")
    await update.message.reply_text("Pending approvals:\n" + "\n".join(lines))


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    registered = ", ".join(sorted(approval_queue.pending_ids())) or "none"
    await update.message.reply_text(
        f"Queue running. Pending: {registered}\n"
        f"Repo: {config.GITHUB_REPO}\n"
        f"Branch: {config.GITHUB_BRANCH}"
    )


async def jobs_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lines = [f"{name}: every {agent.interval_seconds}s" for name, agent in agents_by_name.items()]
    await update.message.reply_text(
        "Active jobs:\n"
        + ("\n".join(lines) if lines else "none")
        + "\n\n/addtopic <text> - article topic add karo\n"
        "/setinterval <job> <seconds> - job ka schedule badlo"
    )


async def addtopic(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = " ".join(context.args).strip()
    agent = agents_by_name.get("article")
    if not text or agent is None:
        await update.message.reply_text("Usage: /addtopic <article topic>")
        return
    agent.topics.append(text)
    settings.set("article", "topics", agent.topics)
    await update.message.reply_text(f"Topic added: {text}")


async def setinterval(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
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
    agent.interval_seconds = seconds
    settings.set(name, "interval_seconds", seconds)
    await update.message.reply_text(f"{name} interval set to {seconds}s")


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    action, proposal_id = query.data.split(":", 1)
    handled, message = await approval_queue.resolve(proposal_id, action == "approve")
    await query.answer()
    if query.message is not None:
        try:
            await query.edit_message_reply_markup(reply_markup=None)
        except Exception:
            pass
        await context.bot.send_message(chat_id=query.message.chat_id, text=message)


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
                social_cfg.get(
                    "templates",
                    ["New article idea: {topic} #blogging"],
                ),
            )
        )
    report_cfg = jobs.get("report", {})
    if report_cfg.get("enabled"):
        agents.append(
            DailyReportAgent(
                approval_queue,
                notify,
                report_cfg.get("interval_seconds", 86400),
            )
        )
    return agents


async def post_init(application: Application) -> None:
    jobs = load_jobs(config.JOBS_FILE)
    for agent in build_agents(jobs):
        agents_by_name[agent.name] = agent
        approval_queue.register_executor(agent.name, agent.execute)
        application.create_task(agent.start())


def main() -> None:
    global application
    if not config.TELEGRAM_BOT_TOKEN:
        raise SystemExit("TELEGRAM_BOT_TOKEN is not set. Copy .env.example to .env and fill it.")
    application = (
        Application.builder()
        .token(config.TELEGRAM_BOT_TOKEN)
        .post_init(post_init)
        .build()
    )
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("pending", pending))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("jobs", jobs_cmd))
    application.add_handler(CommandHandler("addtopic", addtopic))
    application.add_handler(CommandHandler("setinterval", setinterval))
    application.add_handler(CallbackQueryHandler(on_button))
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

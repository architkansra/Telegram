import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_REPO = os.getenv("GITHUB_REPO", "architkansra/Telegram")
GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "main")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY", "")
POSTING_WEBHOOK_URL = os.getenv("POSTING_WEBHOOK_URL", "")
STATE_DIR = os.getenv("STATE_DIR", ".state")
CHAT_ID = os.getenv("CHAT_ID", "")
JOBS_FILE = os.getenv("JOBS_FILE", "jobs.yaml")

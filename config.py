import os

from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_REPO = os.getenv("GITHUB_REPO", "architkansra/Telegram")
GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "vibe/telegram-earning-bot-3c4ce3")
YOUTUBE_COOKIES = os.getenv("YOUTUBE_COOKIES", "")
YOUTUBE_COOKIES_FILE = os.getenv("YOUTUBE_COOKIES_FILE", "")
if not YOUTUBE_COOKIES and YOUTUBE_COOKIES_FILE:
    try:
        with open(YOUTUBE_COOKIES_FILE, encoding="utf-8") as _cookies_handle:
            YOUTUBE_COOKIES = _cookies_handle.read()
    except OSError:
        pass
INSTAGRAM_COOKIES = os.getenv("INSTAGRAM_COOKIES", "")
INSTAGRAM_COOKIES_FILE = os.getenv("INSTAGRAM_COOKIES_FILE", "")
if not INSTAGRAM_COOKIES and INSTAGRAM_COOKIES_FILE:
    try:
        with open(INSTAGRAM_COOKIES_FILE, encoding="utf-8") as _ig_cookies_handle:
            INSTAGRAM_COOKIES = _ig_cookies_handle.read()
    except OSError:
        pass
PIPED_INSTANCES = os.getenv("PIPED_INSTANCES", "")
POSTING_WEBHOOK_URL = os.getenv("POSTING_WEBHOOK_URL", "")
STATE_DIR = os.getenv("STATE_DIR", "state")
CHAT_ID = os.getenv("CHAT_ID", "")
JOBS_FILE = os.getenv("JOBS_FILE", "jobs.yaml")
TELEGRAM_CHANNEL_ID = os.getenv("TELEGRAM_CHANNEL_ID", "")
SHOP_LINK = os.getenv("SHOP_LINK", "")  # Gumroad/adminhub ₹99 GUIDE link (R226 funnel)
SHOP_STARS = int(os.getenv("SHOP_STARS") or 350)  # R239 fix: empty secret (SHOP_STARS: ${{ secrets.X }} = "") pe crash nahi — default 350
DEVTO_API_KEY = os.getenv("DEVTO_API_KEY", "")
HASHNODE_API_KEY = os.getenv("HASHNODE_API_KEY", "")
HASHNODE_HOST = os.getenv("HASHNODE_HOST", "saanchitagents.hashnode.dev")
PINTEREST_TOKEN = os.getenv("PINTEREST_TOKEN", "")
PINTEREST_BOARD_NAME = os.getenv("PINTEREST_BOARD_NAME", "")
PINTEREST_CLIENT_ID = os.getenv("PINTEREST_CLIENT_ID", "")
PINTEREST_CLIENT_SECRET = os.getenv("PINTEREST_CLIENT_SECRET", "")
PINTEREST_REFRESH_TOKEN = os.getenv("PINTEREST_REFRESH_TOKEN", "")
PINTEREST_CRYPT_KEY = os.getenv("PINTEREST_CRYPT_KEY", "")
BLUESKY_HANDLE = os.getenv("BLUESKY_HANDLE", "")
BLUESKY_APP_PASSWORD = os.getenv("BLUESKY_APP_PASSWORD", "")
WORDPRESS_SITE_URL = os.getenv("WORDPRESS_SITE_URL", "")
WORDPRESS_ACCESS_TOKEN = os.getenv("WORDPRESS_ACCESS_TOKEN", "")
BUTTONDOWN_API_KEY = os.getenv("BUTTONDOWN_API_KEY", "")
AMAZON_PARTNER_TAG = os.getenv("AMAZON_PARTNER_TAG", "")
ITCHIO_API_KEY = os.getenv("ITCHIO_API_KEY", "")
ITCHIO_USER = os.getenv("ITCHIO_USER", "")
APIFY_TOKEN = os.getenv("APIFY_TOKEN", "")
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
CLOUDFLARE_API_KEY = os.getenv("CLOUDFLARE_API_KEY", "")
CLOUDFLARE_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID", "")
SAMBANOVA_API_KEY = os.getenv("SAMBANOVA_API_KEY", "")
COHERE_API_KEY = os.getenv("COHERE_API_KEY", "")
ZAI_API_KEY = os.getenv("ZAI_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
JINA_API_KEY = os.getenv("JINA_API_KEY", "")
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY", "")
PLUGSKY_API_KEY = os.getenv("PLUGSKY_API_KEY", "")
NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY", "")
OVH_AI_KEY = os.getenv("OVH_AI_KEY", "")
POLLINATIONS_API_KEY = os.getenv("POLLINATIONS_API_KEY", "")
TYPHOON_API_KEY = os.getenv("TYPHOON_API_KEY", "")
CEREBRAS_API_KEY = os.getenv("CEREBRAS_API_KEY", "")  # R283: free tier ~1M tokens/day
MODELSCOPE_API_KEY = os.getenv("MODELSCOPE_API_KEY", "")
ZEN_API_KEY = os.getenv("ZEN_API_KEY", "")
VAAYA_API_KEY = os.getenv("VAAYA_API_KEY", "")  # R221: dormant — secret dalté hi 200K tokens/din AMAR
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY", "")
MEDIUM_TOKEN = os.getenv("MEDIUM_TOKEN", "")
MASTODON_TOKEN = os.getenv("MASTODON_TOKEN", "")
MASTODON_BASE = os.getenv("MASTODON_BASE", "https://mastodon.social")
NOSTR_NSEC = os.getenv("NOSTR_NSEC", "")
RAPIDAPI_OWNER_ID = os.getenv("RAPIDAPI_OWNER_ID", "")
RAPIDAPI_PLATFORM_URL = os.getenv(
    "RAPIDAPI_PLATFORM_URL", "https://platformv.p.rapidapi.com/v1/apis/rapidapi-file/admin"
)
MINI_APP_URL = os.getenv("MINI_APP_URL", "")
GONKAROUTER_API_KEY = os.getenv("GONKAROUTER_API_KEY", "")  # R238: CSV batch — gonkarouter.io (DeepSeek-V4-Flash, live-tested)
SYNAP402_API_KEY = os.getenv("SYNAP402_API_KEY", "")  # R238: CSV batch — synap402.com (synap-v1, live-tested)
ANYAPI_API_KEY = os.getenv("ANYAPI_API_KEY", "")  # R238: CSV batch — anyapi.ai (free models, live-tested)
DREAMPROMPTING_API_KEY = os.getenv("DREAMPROMPTING_API_KEY", "")  # R239 rescan: dreamprompting.com (compound-mini, live-tested)
MOONDREAM_API_KEY = os.getenv("MOONDREAM_API_KEY", "")  # R239 rescan: moondream.ai (vision-capable, live-tested)
FREEAI_API_KEY = os.getenv("FREEAI_API_KEY", "")  # R239 rescan: free.ai (auto-fast, live-tested)
ELECTRONHUB_API_KEY = os.getenv("ELECTRONHUB_API_KEY", "")  # R239 rescan: electronhub.ai (500+ models, live-tested)
ROUTER9_API_KEY = os.getenv("ROUTER9_API_KEY", "")  # R239 rescan: router9.com (daily quota 08:00 UTC reset, live-tested)
# R242: Trend Engine search keys (LLM nahi - sirf search/feed lane, secrets set hone tak sources khali)
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY") or os.getenv("TAVILY_KEY") or ""
BRAVE_API_KEY = os.getenv("BRAVE_API_KEY") or os.getenv("BRAVE_SEARCH_API_KEY") or ""
EXA_API_KEY = os.getenv("EXA_API_KEY") or os.getenv("EXA_KEY") or ""
FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY") or os.getenv("FIRE_CRAWL_API_KEY") or ""
LINKUP_API_KEY = os.getenv("LINKUP_API_KEY") or os.getenv("LINK_UP_API_KEY") or ""
SERPSEARCH_API_KEY = os.getenv("SERPSEARCH_API_KEY") or os.getenv("SERP_SEARCH_API_KEY") or ""
PARALLEL_API_KEY = os.getenv("PARALLEL_API_KEY") or os.getenv("PARALLELAI_API_KEY") or ""
QSTASH_TOKEN = os.getenv("QSTASH_TOKEN") or os.getenv("QSTASH_API_KEY") or ""
QSTASH_API_KEY = QSTASH_TOKEN
DECEPTICON_API_URL = os.getenv("DECEPTICON_API_URL", "").rstrip("/")
DECEPTICON_WORKSPACE_PATH = os.getenv("DECEPTICON_WORKSPACE_PATH", "")
DECEPTICON_ASSISTANT = os.getenv("DECEPTICON_ASSISTANT", "") or "soundwave"
DECEPTICON_SCAN_MODE = os.getenv("DECEPTICON_SCAN_MODE", "") or "quick"

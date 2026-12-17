"""MESSAGE ROUTER — har kaam ka apna group, chat scatter khatam.

8 lanes:
  clips       — campaign digest + join buttons (CLIP FACTORY)
  posts       — post success / kya kamaya
  fails       — failed posts
  errors      — system errors
  manual      — manual-work reminders
  suggestions — suggestions / trend ideas
  money       — money tracking (stars, earnings, payouts)
  status      — bot dead/freeze/active (WATCHDOG)

Jis group me `/routehere <lane>` likho wo us lane ka ghar ban jata hai.
Lane bind nahi hai to message owner chat me jata hai (purana behavior).
"""

import json
import os

import config

ROUTES_PATH = os.path.join(config.STATE_DIR, "message_routes.json")
LANES = ("clips", "posts", "fails", "errors", "manual", "suggestions", "money", "status")
LANE_LABELS = {
    "clips": "🎬 CLIP FACTORY — campaigns + join buttons",
    "posts": "📣 POST HITS — kya post hua, kya kamaya",
    "fails": "💥 POST FAILS — fail hue posts",
    "errors": "🔧 SYSTEM ERRORS — bot ke andar kya toota",
    "manual": "🧑‍🔧 MANUAL REMINDERS — tere haath ke kaam",
    "suggestions": "💡 SUGGESTIONS — ideas + trends",
    "money": "💰 MONEY TRACKING — kamai/payout ledger",
    "status": "🚦 BOT STATUS — dead/freeze/alive (watchdog)",
}


def _load() -> dict:
    try:
        with open(ROUTES_PATH, encoding="utf-8") as handle:
            return json.load(handle)
    except Exception:
        return {}


def _save(routes: dict) -> None:
    try:
        os.makedirs(os.path.dirname(ROUTES_PATH), exist_ok=True)
        with open(ROUTES_PATH, "w", encoding="utf-8") as handle:
            json.dump(routes, handle)
    except OSError:
        pass


def set_route(lane: str, chat_id: int, title: str = "") -> bool:
    if lane not in LANES:
        return False
    routes = _load()
    routes[lane] = {
        "chat_id": int(chat_id),
        "title": title or "",
        "ts": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
    }
    _save(routes)
    return True


def clear_route(lane: str) -> bool:
    if lane not in LANES:
        return False
    routes = _load()
    removed = routes.pop(lane, None)
    if removed is None:
        return False
    _save(routes)
    return True


def get_route(lane: str) -> int | None:
    routes = _load()
    entry = routes.get(lane)
    if entry and entry.get("chat_id"):
        return int(entry["chat_id"])
    if lane == "clips":
        try:
            with open(os.path.join(config.STATE_DIR, "clip_chat.json"), encoding="utf-8") as handle:
                data = json.load(handle)
            return int(data["chat_id"]) if data.get("chat_id") else None
        except Exception:
            return None
    return None


def routes_summary() -> str:
    routes = _load()
    lines = ["🚦 MESSAGE ROUTES", ""]
    for lane in LANES:
        entry = routes.get(lane)
        if entry:
            lines.append(f"✅ {LANE_LABELS[lane]} → {entry.get('title') or entry['chat_id']}")
        else:
            lines.append(f"⬜ {LANE_LABELS[lane]} → (owner chat)")
    lines += ["", "Bind karne ke liye group me: /routehere <lane>"]
    lines.append("Hatane ke liye: /routeoff <lane>")
    return "\n".join(lines)


def send_lane(lane: str, text: str, token: str = "", fallback_chat: str = "") -> bool:
    """Sync send (watchdog/CLI bhi use kar sake). Bind nahi to fallback_chat."""
    if lane not in LANES:
        return False
    chat_id = get_route(lane)
    if not chat_id:
        if not fallback_chat:
            fallback_chat = config.CHAT_ID or ""
        if not fallback_chat:
            print(f"router {lane}: DROP (no route, no fallback) — text log me:\n{text[:300]}")
            return False
        chat_id = fallback_chat
    token = token or os.environ.get("TELEGRAM_BOT_TOKEN", "")
    if not token:
        print(f"router {lane}: skip (token missing) — text log me:\n{text[:300]}")
        return False
    try:
        import httpx

        response = httpx.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": text[:4000], "disable_web_page_preview": True},
            timeout=30,
        )
        return response.status_code == 200
    except Exception as exc:
        print(f"router {lane} send fail: {type(exc).__name__}: {str(exc)[:120]}")
        return False

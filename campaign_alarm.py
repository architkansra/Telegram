"""CAMPAIGN ALARM — post hote hi Telegram pe real-link alarm + campaign update ledger.

Flow:
  1. posted_alarm()  — posts lane pe alarm: platform, campaign, title, REAL post link
  2. campaign ledger — state/campaign_updates.jsonl me entry (platform, link, ts, cr_status=pending)
  3. CR reminder     — join_url ho to manual lane pe 30-min window alert
"""

import json
import os
from datetime import datetime, timezone

import config

LEDGER_PATH = os.path.join(config.STATE_DIR, "campaign_updates.jsonl")


def record_update(campaign: str, platform: str, link: str, title: str = "", join_url: str = "") -> dict:
    entry = {
        "campaign": campaign,
        "title": title[:120],
        "platform": platform,
        "link": link,
        "join_url": join_url,
        "cr_status": "pending" if join_url else "n/a",
        "ts": datetime.now(timezone.utc).isoformat(),
    }
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        with open(LEDGER_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass
    return entry


def pending_submits() -> list[dict]:
    if not os.path.exists(LEDGER_PATH):
        return []
    pending = []
    try:
        for line in open(LEDGER_PATH, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if item.get("cr_status") == "pending":
                pending.append(item)
    except OSError:
        return []
    return pending


def mark_submitted(campaign: str, link: str) -> bool:
    if not os.path.exists(LEDGER_PATH):
        return False
    entries = []
    changed = False
    try:
        for line in open(LEDGER_PATH, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                continue
            if item.get("campaign") == campaign and item.get("link") == link and item.get("cr_status") == "pending":
                item["cr_status"] = "submitted"
                item["submitted_ts"] = datetime.now(timezone.utc).isoformat()
                changed = True
            entries.append(item)
        if changed:
            with open(LEDGER_PATH, "w", encoding="utf-8") as handle:
                for item in entries:
                    handle.write(json.dumps(item) + "\n")
    except OSError:
        return False
    return changed


def posted_alarm(campaign: str, platform: str, link: str, title: str = "", join_url: str = "") -> None:
    import router

    entry = record_update(campaign, platform, link, title, join_url)
    plat_icon = "📣" if platform == "instagram" else "📺"
    text = (
        f"🚨 POST ALARM — {plat_icon} {platform.upper()} pe LIVE\n"
        f"🎬 {title[:70] or campaign}\n"
        f"🏷️ Campaign: {campaign}\n"
        f"🔗 LINK: {link}\n"
        f"📊 Status: posted | CR: {entry['cr_status']}"
    )
    try:
        router.send_lane("posts", text, fallback_chat=os.environ.get("CHAT_ID", ""))
    except Exception:
        pass
    if join_url:
        try:
            router.send_lane(
                "manual",
                "🚨 CR SUBMIT — 30 MIN WINDOW\n"
                f"🎬 {title[:50] or campaign} ({campaign}) {platform} pe live\n"
                f"🔗 Post: {link}\n"
                f"🔗 Submit: {join_url}\n"
                "⚠️ CR dashboard me link daal ke submit karo — window miss = payout zero",
                fallback_chat=os.environ.get("CHAT_ID", ""),
            )
        except Exception:
            pass

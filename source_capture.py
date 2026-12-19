"""SOURCE CAPTURE — Part B ka aakhri tukda.

Campaign radar jo video-source links nikaalta hai (rules files me), unke
piiche ke NAYE videos pakadta hai — zero-cost, no login:
- YouTube: @handle → channel page se channel_id (public HTML), phir official
  RSS feed (youtube.com/feeds/videos.xml) — ye official public feed hai.
- Kick: public channel API (koi key nahi chahiye; fail ho to honest skip).
- Instagram/X: public fetch possible nahi — "manual" mark, jhooth nahi.

Har naya video state/source_capture/videos.jsonl me "ready" status ke saath
jata hai — clipping ke waqt wahi se uthaya jayega.
"""

import json
import os
import re
from datetime import datetime, timezone

import httpx

import config

STATE_DIR = os.path.join(config.STATE_DIR, "source_capture")
VIDEOS_PATH = os.path.join(STATE_DIR, "videos.jsonl")
STATE_PATH = os.path.join(STATE_DIR, "state.json")
RULES_DIR = os.path.join(config.STATE_DIR, "campaign_radar", "rules")
TIMEOUT = 20
UA = "Mozilla/5.0 (compatible; SaanchitAgents/1.0; +https://t.me/saanchitagents)"
HEADERS = {
    "User-Agent": UA,
    "Accept-Language": "en-US,en;q=0.9",
}
COOKIES = {"SOCS": "CAI"}
VIDEOS_PER_SOURCE = 3


def _load_jsonl(path: str) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except Exception:
        return []


def _append_video(entry: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(VIDEOS_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def _record(note: str, error: bool = False) -> None:
    try:
        import errorbox

        if error:
            errorbox.record_error("source_capture", note, heal="agle run me dobara try hoga")
        else:
            errorbox.record_event("source_capture", "cycle", note)
    except Exception:
        pass


def _campaign_sources() -> list[tuple[str, str]]:
    """(campaign_brand, source_url) — rules files se."""
    out = []
    try:
        for name in sorted(os.listdir(RULES_DIR)):
            if not name.endswith(".md"):
                continue
            path = os.path.join(RULES_DIR, name)
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
            brand_m = re.search(r"^# (.+)$", text, re.M)
            brand = brand_m.group(1) if brand_m else name[:-3]
            sec = re.search(r"## Video sources.*?\n((?:- .+\n?)+)", text)
            if not sec:
                continue
            for line in sec.group(1).splitlines():
                url = line.lstrip("- ").strip()
                if url.startswith("http"):
                    out.append((brand.split(" — ")[0], url))
    except OSError:
        pass
    return out


async def _resolve_youtube_channel(client: httpx.AsyncClient, handle_url: str) -> str | None:
    try:
        response = await client.get(handle_url, headers=HEADERS, cookies=COOKIES)
        if response.status_code != 200:
            return None
        m = re.search(r'"channelId":"(UC[\w-]{22})"', response.text) or re.search(
            r"channel/(UC[\w-]{22})", response.text
        )
        return m.group(1) if m else None
    except Exception:
        return None


async def _latest_youtube(client: httpx.AsyncClient, channel_id: str) -> list[dict]:
    try:
        response = await client.get(
            f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"
        )
        if response.status_code != 200:
            return []
        entries = re.findall(
            r"<entry>.*?<yt:videoId>([\w-]{6,20})</yt:videoId>.*?<title>(.*?)</title>.*?<published>(.*?)</published>",
            response.text,
            re.S,
        )
        return [
            {"video_id": vid, "title": title, "published": pub}
            for vid, title, pub in entries[:VIDEOS_PER_SOURCE]
        ]
    except Exception:
        return []


def _campaign_twitch_handles() -> list[tuple[str, str]]:
    """(brand, twitch_handle) — rules files ke description se."""
    out = []
    try:
        for name in sorted(os.listdir(RULES_DIR)):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(RULES_DIR, name), encoding="utf-8") as handle:
                text = handle.read()
            brand_m = re.search(r"^# (.+)$", text, re.M)
            brand = (brand_m.group(1) if brand_m else name[:-3]).split(" — ")[0]
            m = re.search(r"twitch\.tv/([A-Za-z0-9_]{3,25})", text, re.I)
            if not m:
                m = re.search(r"twitch[^\n@]{0,40}?@([A-Za-z0-9_]{3,25})", text, re.I)
            if m:
                out.append((brand, m.group(1)))
    except OSError:
        pass
    return out


def _twitch_vods(handle: str) -> list[dict]:
    """Channel ki latest VODs — yt-dlp flat playlist (no login)."""
    try:
        import subprocess

        proc = subprocess.run(
            [
                "yt-dlp",
                "--flat-playlist",
                "--print",
                "%(id)s\t%(title)s\t%(upload_date)s",
                "--playlist-items",
                "1-5",
                "--no-warnings",
                f"https://www.twitch.tv/{handle}/videos",
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        out = []
        for line in proc.stdout.splitlines():
            parts = line.split("\t")
            if parts and parts[0]:
                out.append({
                    "video_id": parts[0],
                    "title": parts[1] if len(parts) > 1 else "",
                    "published": parts[2] if len(parts) > 2 else "",
                })
        return out
    except Exception:
        return []


def _youtube_videos(url: str) -> list[dict]:
    try:
        import subprocess

        proc = subprocess.run(
            [
                "yt-dlp",
                "--flat-playlist",
                "--print",
                "%(id)s\t%(title)s\t%(upload_date)s",
                "--playlist-items",
                "1-5",
                "--no-warnings",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if proc.returncode != 0:
            return []
        out = []
        for line in proc.stdout.splitlines():
            parts = line.split("\t")
            if parts and parts[0]:
                out.append({
                    "video_id": parts[0],
                    "title": parts[1] if len(parts) > 1 else "",
                    "published": parts[2] if len(parts) > 2 else "",
                })
        return out
    except Exception:
        return []


async def run_once() -> dict:
    seen = set()
    for entry in _load_jsonl(VIDEOS_PATH):
        seen.add(entry.get("video_id") or entry.get("url"))
    sources = _campaign_sources()
    new = 0
    per_kind = {"youtube": 0, "kick": 0, "manual": 0, "twitch": 0}
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True, headers=HEADERS, cookies=COOKIES) as client:
        for brand, url in sources:
            low = url.lower()
            if "youtube.com/@" in low or "youtube.com/c/" in low or "youtube.com/channel/" in low:
                cid = None
                m = re.search(r"channel/(UC[\w-]{22})", url)
                if m:
                    cid = m.group(1)
                if not cid:
                    cid = await _resolve_youtube_channel(client, url)
                if not cid:
                    _append_video({"ts": _now(), "campaign": brand, "source": url, "kind": "youtube", "status": "unresolved"})
                    continue
                for vid in await _latest_youtube(client, cid):
                    if vid["video_id"] in seen:
                        continue
                    seen.add(vid["video_id"])
                    _append_video({
                        "ts": _now(),
                        "campaign": brand,
                        "source": url,
                        "kind": "youtube",
                        "video_id": vid["video_id"],
                        "title": vid["title"],
                        "published": vid["published"],
                        "url": f"https://www.youtube.com/watch?v={vid['video_id']}",
                        "status": "ready",
                    })
                    new += 1
                    per_kind["youtube"] += 1
            elif "youtube.com/" in low or "youtu.be/" in low:
                videos = _youtube_videos(url)
                if not videos:
                    if url not in seen:
                        seen.add(url)
                        _append_video({"ts": _now(), "campaign": brand, "source": url, "kind": "youtube", "status": "unresolved"})
                    continue
                for vid in videos:
                    video_id = vid.get("video_id")
                    if not video_id or video_id in seen:
                        continue
                    seen.add(video_id)
                    _append_video({
                        "ts": _now(),
                        "campaign": brand,
                        "source": url,
                        "kind": "youtube",
                        "video_id": video_id,
                        "title": vid.get("title", ""),
                        "published": vid.get("published", ""),
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "status": "ready",
                    })
                    new += 1
                    per_kind["youtube"] += 1
            elif "kick.com/" in low:
                slug = url.rstrip("/").split("/")[-1]
                try:
                    response = await client.get(f"https://kick.com/api/v2/channels/{slug}")
                    ok = response.status_code == 200
                except Exception:
                    ok = False
                _append_video({
                    "ts": _now(),
                    "campaign": brand,
                    "source": url,
                    "kind": "kick",
                    "status": "ready" if ok else "unresolved",
                })
                per_kind["kick"] += 1
            else:
                if url in seen:
                    continue
                seen.add(url)
                _append_video({"ts": _now(), "campaign": brand, "source": url, "kind": "manual", "status": "manual"})
                per_kind["manual"] += 1
        for brand, twitch_handle in _campaign_twitch_handles():
            key = f"twitch:{twitch_handle.lower()}"
            if key in seen:
                continue
            seen.add(key)
            vods = _twitch_vods(twitch_handle)
            if not vods:
                _append_video({"ts": _now(), "campaign": brand, "source": f"https://www.twitch.tv/{twitch_handle}", "kind": "twitch", "status": "unresolved"})
                per_kind["twitch"] = per_kind.get("twitch", 0) + 1
                continue
            for vod in vods:
                if vod["video_id"] in seen:
                    continue
                seen.add(vod["video_id"])
                _append_video({
                    "ts": _now(),
                    "campaign": brand,
                    "source": f"https://www.twitch.tv/{twitch_handle}",
                    "kind": "twitch",
                    "video_id": vod["video_id"],
                    "title": vod["title"],
                    "published": vod["published"],
                    "url": f"https://www.twitch.tv/videos/{vod['video_id']}",
                    "status": "ready",
                })
                new += 1
                per_kind["twitch"] = per_kind.get("twitch", 0) + 1
    state = {
        "last_run": _now(),
        "sources": len(sources),
        "new_videos": new,
        "per_kind": per_kind,
    }
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(STATE_PATH, "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass
    _record(f"{len(sources)} sources, {new} naye videos ready, kind={per_kind}")
    return state


def ready_videos(limit: int = 5) -> list[dict]:
    out = []
    for entry in reversed(_load_jsonl(VIDEOS_PATH)):
        if entry.get("status") == "ready" and entry.get("kind") in ("youtube", "twitch"):
            out.append(entry)
            if len(out) >= limit:
                break
    return out


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()

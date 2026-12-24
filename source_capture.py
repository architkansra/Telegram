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

import asyncio
import html
import json
import os
import re
import subprocess
import tempfile
from datetime import datetime, timedelta, timezone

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
INSTAGRAM_RETRY_COOLDOWN_HOURS = 6


def _load_jsonl(path: str) -> list[dict]:
    try:
        with open(path, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except Exception:
        return []


def _recent_instagram_failures() -> set[tuple[str, str]]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=INSTAGRAM_RETRY_COOLDOWN_HOURS)
    failed = set()
    for entry in _load_jsonl(VIDEOS_PATH):
        if entry.get("kind") != "instagram" or entry.get("status") != "unresolved":
            continue
        try:
            ts = datetime.fromisoformat(str(entry.get("ts", "")).replace("Z", "+00:00"))
            if ts.tzinfo is None:
                ts = ts.replace(tzinfo=timezone.utc)
            if ts >= cutoff:
                failed.add((str(entry.get("campaign") or ""), str(entry.get("source") or "")))
        except (TypeError, ValueError):
            continue
    return failed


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


async def _latest_youtube_feed(client: httpx.AsyncClient, feed_url: str) -> list[dict]:
    try:
        response = await client.get(feed_url)
        if response.status_code != 200:
            return []
        entries = re.findall(
            r"<entry>.*?<yt:videoId>([\w-]{6,20})</yt:videoId>.*?<title>(.*?)</title>.*?<published>(.*?)</published>",
            response.text,
            re.S,
        )
        return [
            {"video_id": vid, "title": html.unescape(title), "published": pub}
            for vid, title, pub in entries[:VIDEOS_PER_SOURCE]
        ]
    except Exception:
        return []


async def _latest_youtube(client: httpx.AsyncClient, channel_id: str) -> list[dict]:
    return await _latest_youtube_feed(client, f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}")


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


def _flat_playlist_vods(url: str) -> list[dict]:
    try:
        import subprocess

        proc = subprocess.run(
            [
                "yt-dlp",
                "--flat-playlist",
                "--print",
                "%(id)s\t%(title)s\t%(upload_date)s\t%(webpage_url)s",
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
                    "url": parts[3] if len(parts) > 3 and parts[3] else "",
                })
        return out
    except Exception:
        return []


def search_youtube(query: str, limit: int = VIDEOS_PER_SOURCE) -> list[dict]:
    query = " ".join(str(query or "").split())[:120]
    if not query:
        return []
    try:
        import subprocess

        proc = subprocess.run(
            [
                "yt-dlp",
                "--flat-playlist",
                "--print",
                "%(id)s\t%(title)s\t%(upload_date)s\t%(url)s",
                "--no-warnings",
                f"ytsearch{limit}:{query}",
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
            if len(parts) < 4 or not parts[0]:
                continue
            title = html.unescape(parts[1]).strip()
            if not title or title.lower() == "private video":
                continue
            video_id = parts[0]
            if video_id == "NA":
                continue
            published = "" if parts[2] == "NA" else parts[2]
            url = parts[3] if parts[3] and parts[3] != "NA" else f"https://www.youtube.com/watch?v={video_id}"
            out.append({
                "video_id": video_id,
                "title": title,
                "published": published,
                "url": url,
                "kind": "youtube",
            })
        return out[:limit]
    except Exception:
        return []


async def search_youtube_api_anything(query: str, limit: int = VIDEOS_PER_SOURCE) -> list[dict]:
    query = " ".join(str(query or "").split())[:120]
    if not query:
        return []
    try:
        import anything_api

        res = await anything_api.call(
            "youtube",
            "search",
            {"q": query},
            fields="id,title,channel",
            timeout=45,
        )
        if not res.get("ok"):
            return []
        out = []
        for row in res.get("data") or []:
            video_id = str((row or {}).get("id") or "")
            title = str((row or {}).get("title") or "").strip()
            if not video_id or not title or title.lower() == "private video":
                continue
            out.append({
                "video_id": video_id,
                "title": title,
                "published": "",
                "url": f"https://www.youtube.com/watch?v={video_id}",
                "kind": "youtube",
            })
        return out[:limit]
    except Exception:
        return []


def _youtube_search_candidates() -> list[dict]:
    try:
        import campaign_radar

        return [camp for camp in campaign_radar.eligible_joined_campaigns() if not camp.get("sources")]
    except Exception:
        return []


def _time_range(title: str) -> dict:
    match = re.search(r"\((\d{1,2}:\d{2}:\d{2})\s*-\s*(\d{1,2}:\d{2}:\d{2})\)", title or "")
    if not match:
        return {}
    return {"clip_start": match.group(1), "clip_end": match.group(2)}


def _direct_video(url: str, title: str = "") -> dict | None:
    match = re.search(r"twitch\.tv/videos/(\d+)", url)
    if match:
        return {
            "video_id": match.group(1),
            "title": title or f"Twitch {match.group(1)}",
            "published": "",
            "url": url,
            "kind": "twitch",
            **_time_range(title),
        }
    match = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{6,20})", url)
    if match:
        return {
            "video_id": match.group(1),
            "title": title or match.group(1),
            "published": "",
            "url": url,
            "kind": "youtube",
            **_time_range(title),
        }
    match = re.search(r"tiktok\.com/@([^/]+)/video/(\d+)", url)
    if match:
        return {
            "video_id": match.group(2),
            "title": title or match.group(2),
            "published": "",
            "url": url,
            "kind": "tiktok",
            **_time_range(title),
        }
    match = re.search(r"instagram\.com/(?:p|reel)/([A-Za-z0-9_-]+)", url)
    if match:
        return {
            "video_id": match.group(1),
            "title": title or match.group(1),
            "published": "",
            "url": url,
            "kind": "instagram",
            **_time_range(title),
        }
    match = re.search(r"(?:x\.com|twitter\.com)/[^/]+/status(?:es)?/(\d+)", url)
    if match:
        return {
            "video_id": match.group(1),
            "title": title or match.group(1),
            "published": "",
            "url": url,
            "kind": "x",
            **_time_range(title),
        }
    if re.search(r"\.mp4(?:$|\?)", url, re.I):
        return {
            "video_id": re.sub(r"[^a-zA-Z0-9_-]", "_", url)[-80:],
            "title": title or "Direct video",
            "published": "",
            "url": url,
            "kind": "direct",
            **_time_range(title),
        }
    return None


async def _reachclipping_resources(client: httpx.AsyncClient, url: str) -> tuple[list[dict], str]:
    try:
        response = await client.get(url, headers=HEADERS, cookies=COOKIES)
    except Exception as exc:
        return [], f"{type(exc).__name__}: {str(exc)[:80]}"
    if response.status_code != 200:
        return [], f"non-200 ({response.status_code})"
    resources = []
    for tag in re.findall(r'<a\b[^>]*class="docs-resource-card"[^>]*>.*?</a>', response.text, re.S):
        href_match = re.search(r'href="([^"]+)"', tag)
        title_match = re.search(r'<div class="docs-resource-title">(.*?)</div>', tag, re.S)
        if not href_match or not title_match:
            continue
        title = html.unescape(re.sub(r"<[^>]+>", "", title_match.group(1))).strip()
        resources.append({
            "url": html.unescape(href_match.group(1)),
            "title": title,
            **_time_range(title),
        })
    return resources, ""


async def _anything_youtube(url: str) -> list[dict] | None:
    try:
        import anything_api

        low = url.lower()
        if "playlist" in low:
            match = re.search(r"[?&]list=([A-Za-z0-9_-]+)", url)
            if not match:
                return None
            result = await anything_api.call(
                "youtube",
                "listPlaylistVideos",
                {"playlistId": match.group(1)},
                fields="videoId,title,channel,duration",
            )
            if not result.get("ok"):
                return None
            rows = result.get("data") if isinstance(result.get("data"), list) else []
            out = []
            for row in rows:
                video_id = row.get("videoId") or row.get("id")
                if video_id:
                    out.append({
                        "video_id": video_id,
                        "title": row.get("title") or video_id,
                        "published": "",
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "kind": "youtube",
                    })
            return out[:VIDEOS_PER_SOURCE]
        match = re.search(r"youtube\.com/@([^/?]+)", url)
        if not match:
            return None
        result = await anything_api.call(
            "youtube",
            "listChannelVideos",
            {"handle": match.group(1)},
            fields="id,title,published",
        )
        if not result.get("ok"):
            return None
        rows = result.get("data") if isinstance(result.get("data"), list) else []
        out = []
        for row in rows:
            video_id = row.get("id") or row.get("videoId")
            if video_id:
                out.append({
                    "video_id": video_id,
                    "title": row.get("title") or video_id,
                    "published": row.get("published") or "",
                    "url": f"https://www.youtube.com/watch?v={video_id}",
                    "kind": "youtube",
                })
        return out[:VIDEOS_PER_SOURCE]
    except Exception:
        return None


async def _youtube_rss(url: str, client: httpx.AsyncClient) -> list[dict]:
    low = url.lower()
    if "playlist" in low:
        match = re.search(r"[?&]list=([A-Za-z0-9_-]+)", url)
        if not match:
            return []
        return await _latest_youtube_feed(client, f"https://www.youtube.com/feeds/videos.xml?playlist_id={match.group(1)}")
    channel_id = None
    match = re.search(r"channel/(UC[\w-]{22})", url)
    if match:
        channel_id = match.group(1)
    if not channel_id and ("youtube.com/@" in low or "youtube.com/c/" in low):
        channel_id = await _resolve_youtube_channel(client, url)
    if not channel_id:
        return []
    return await _latest_youtube(client, channel_id)


def _yt_dlp_instagram(url: str) -> tuple[list[dict], str]:
    match = re.search(r"instagram\.com/([^/?]+)", url)
    if not match:
        return [], "invalid instagram url"
    handle = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix="ig-cookies-", delete=False)
    try:
        with handle:
            handle.write(config.INSTAGRAM_COOKIES)
        os.chmod(handle.name, 0o600)
    except Exception:
        try:
            os.remove(handle.name)
        except OSError:
            pass
        raise
    try:
        result = subprocess.run(
            [
                "yt-dlp",
                "--cookies",
                handle.name,
                "--flat-playlist",
                "--playlist-end",
                str(VIDEOS_PER_SOURCE),
                "--print",
                "%(id)s|%(title)s|%(url)s",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
    finally:
        try:
            os.remove(handle.name)
        except OSError:
            pass
    if result.returncode != 0:
        return [], (result.stderr or result.stdout or "")[-120:]
    out = []
    for line in result.stdout.splitlines():
        parts = line.split("|")
        if len(parts) < 3 or not parts[0].strip():
            continue
        video_id = parts[0].strip()
        post_url = parts[2].strip()
        if "instagram.com" not in post_url:
            post_url = f"https://www.instagram.com/p/{video_id}/"
        out.append({
            "video_id": video_id,
            "title": parts[1].strip() or video_id,
            "published": "",
            "url": post_url,
            "kind": "instagram",
        })
    return out[:VIDEOS_PER_SOURCE], ""


async def _instagram_cookie_fallback(url: str, reason: str) -> tuple[list[dict], str]:
    if not getattr(config, "INSTAGRAM_COOKIES", ""):
        return [], reason
    try:
        return await asyncio.to_thread(_yt_dlp_instagram, url)
    except Exception as exc:
        return [], f"{type(exc).__name__}: {str(exc)[:80]}"


async def _anything_instagram(url: str) -> tuple[list[dict], str]:
    try:
        import anything_api

        match = re.search(r"instagram\.com/([^/?]+)", url)
        if not match:
            return [], "invalid instagram url"
        result = await anything_api.call(
            "instagram",
            "getPosts",
            {"username": match.group(1)},
            fields="node.code,node.media_type,node.caption.text,node.accessibility_caption",
        )
        if not result.get("ok"):
            reason = str(result.get("reason") or "api-anything fail")[:80]
            return await _instagram_cookie_fallback(url, reason)
        rows = result.get("data") if isinstance(result.get("data"), list) else []
        out = []
        for row in rows:
            code = row.get("node.code")
            if not code:
                continue
            media_type = str(row.get("node.media_type") or "").lower()
            if media_type and "video" not in media_type and "reel" not in media_type:
                continue
            title = row.get("node.caption.text") or row.get("node.accessibility_caption") or code
            out.append({
                "video_id": code,
                "title": title,
                "published": "",
                "url": f"https://www.instagram.com/p/{code}/",
                "kind": "instagram",
            })
        return out[:VIDEOS_PER_SOURCE], ""
    except Exception as exc:
        return await _instagram_cookie_fallback(url, f"{type(exc).__name__}: {str(exc)[:80]}")


async def run_once() -> dict:
    try:
        with open(STATE_PATH, encoding="utf-8") as handle:
            previous_state = json.load(handle)
    except Exception:
        previous_state = {}
    seen = set()
    for entry in _load_jsonl(VIDEOS_PATH):
        seen.add(entry.get("video_id") or entry.get("url"))
    recent_instagram_failures = _recent_instagram_failures()
    sources = _campaign_sources()
    queue = [(brand, url, "") for brand, url in sources]
    queue.extend(
        (brand, f"https://www.twitch.tv/{handle}/videos", "")
        for brand, handle in _campaign_twitch_handles()
    )
    source_count = len(queue)
    processed = set()
    new = 0
    per_kind = {"youtube": 0, "kick": 0, "manual": 0, "twitch": 0}

    def add_ready(brand: str, source: str, vid: dict) -> None:
        nonlocal new
        key = vid.get("video_id") or vid.get("url")
        if not key or key in seen:
            return
        seen.add(key)
        kind = vid.get("kind") or "direct"
        entry = {
            "ts": _now(),
            "campaign": brand,
            "source": source,
            "kind": kind,
            "video_id": vid.get("video_id") or "",
            "title": vid.get("title") or "",
            "published": vid.get("published") or "",
            "url": vid.get("url") or source,
            "status": "ready",
        }
        for field in ("clip_start", "clip_end"):
            if vid.get(field):
                entry[field] = vid[field]
        _append_video(entry)
        new += 1
        per_kind[kind] = per_kind.get(kind, 0) + 1

    def add_other(brand: str, source: str, kind: str, status: str) -> None:
        if source in seen:
            return
        seen.add(source)
        _append_video({
            "ts": _now(),
            "campaign": brand,
            "source": source,
            "kind": kind,
            "status": status,
        })
        per_kind[kind] = per_kind.get(kind, 0) + 1

    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True, headers=HEADERS, cookies=COOKIES) as client:
        while queue:
            brand, url, title = queue.pop(0)
            key = (brand, url)
            if key in processed:
                continue
            processed.add(key)
            low = url.lower()
            direct = _direct_video(url, title)
            if direct:
                add_ready(brand, url, direct)
                continue
            if "reachclipping.com/" in low:
                resources, err = await _reachclipping_resources(client, url)
                if err:
                    add_other(brand, url, "reachclipping", "unresolved")
                    _record(f"reachclipping {url}: {err}", error=True)
                    continue
                if not resources:
                    add_other(brand, url, "reachclipping", "unresolved")
                for resource in resources:
                    queue.append((brand, resource["url"], resource["title"]))
                continue
            if "youtube.com/" in low or "youtu.be" in low:
                videos = await _anything_youtube(url)
                if not videos:
                    videos = await _youtube_rss(url, client)
                if not videos:
                    add_other(brand, url, "youtube", "unresolved")
                    continue
                for vid in videos:
                    vid.setdefault("kind", "youtube")
                    vid["url"] = vid.get("url") or f"https://www.youtube.com/watch?v={vid['video_id']}"
                    add_ready(brand, url, vid)
                continue
            if "twitch.tv/" in low:
                playlist_url = url if "/videos" in low else url.rstrip("/") + "/videos"
                vods = _flat_playlist_vods(playlist_url)
                if not vods:
                    add_other(brand, url, "twitch", "unresolved")
                    continue
                for vod in vods:
                    vod.setdefault("kind", "twitch")
                    vod["url"] = vod.get("url") or f"https://www.twitch.tv/videos/{vod['video_id']}"
                    add_ready(brand, url, vod)
                continue
            if "kick.com/" in low:
                playlist_url = url if "/videos" in low else url.rstrip("/") + "/videos"
                vods = _flat_playlist_vods(playlist_url)
                if not vods:
                    add_other(brand, url, "kick", "unresolved")
                    continue
                slug = url.rstrip("/").split("/")[-1]
                if slug == "videos":
                    slug = url.rstrip("/").split("/")[-2]
                for vod in vods:
                    vod.setdefault("kind", "kick")
                    vod["url"] = vod.get("url") or f"https://kick.com/{slug}/videos/{vod['video_id']}"
                    add_ready(brand, url, vod)
                continue
            if "instagram.com/" in low:
                if (brand, url) in recent_instagram_failures:
                    continue
                videos, err = await _anything_instagram(url)
                if err:
                    add_other(brand, url, "instagram", "unresolved")
                    _record(f"instagram {url}: {err}", error=True)
                    continue
                if not videos:
                    add_other(brand, url, "instagram", "unresolved")
                    continue
                for vid in videos:
                    add_ready(brand, url, vid)
                continue
            if "tiktok.com/@" in low:
                vods = _flat_playlist_vods(url)
                if not vods:
                    add_other(brand, url, "manual", "manual")
                    continue
                for vod in vods:
                    vod.setdefault("kind", "tiktok")
                    handle = re.search(r"tiktok\.com/@([^/]+)", url)
                    if handle and vod.get("video_id"):
                        vod["url"] = vod.get("url") or f"https://www.tiktok.com/@{handle.group(1)}/video/{vod['video_id']}"
                    add_ready(brand, url, vod)
                continue
            try:
                import universal_video

                universal = universal_video.probe_video_url(url)
            except Exception:
                universal = None
            if universal:
                add_ready(brand, url, universal)
            else:
                add_other(brand, url, "manual", "manual")
    search_count = 0
    try:
        search_cursor = int(previous_state.get("search_cursor") or 0)
    except (TypeError, ValueError):
        search_cursor = 0
    candidates = _youtube_search_candidates()
    if candidates:
        camp = candidates[search_cursor % len(candidates)]
        query = " ".join(str(camp.get("brand") or camp.get("title") or "").split())[:120]
        if query and query != "?":
            brand = str(camp.get("brand") or query)
            videos = search_youtube(query)
            if not videos:
                videos = await search_youtube_api_anything(query)
            for vid in videos:
                add_ready(brand, f"ytsearch:{query}", vid)
            search_count = 1
            search_cursor += 1
    state = {
        "last_run": _now(),
        "sources": source_count,
        "new_videos": new,
        "per_kind": per_kind,
        "searches": search_count,
        "search_cursor": search_cursor,
    }
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(STATE_PATH, "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass
    _record(f"{source_count} sources, {new} naye videos ready, kind={per_kind}, searches={search_count}")
    return state


def ready_videos(limit: int | None = 5) -> list[dict]:
    out = []
    for entry in reversed(_load_jsonl(VIDEOS_PATH)):
        if entry.get("status") == "ready" and (entry.get("video_id") or entry.get("url")):
            out.append(entry)
            if limit is not None and len(out) >= limit:
                break
    return out


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()

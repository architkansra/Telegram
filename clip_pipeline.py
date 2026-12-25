"""CLIP PIPELINE — Part C ka engine.

Joined campaigns ke ready source videos se clips banata hai:
  yt-dlp (partial download, 0s-2min default section) → ffmpeg full-frame scale/pad 9:16 →
  drafts/clips/<campaign>/<video_id>.mp4 + caption file (#ad disclosure).

Har (campaign, video) pair sirf EK baar banta hai (manifest me tracked).
Bot cycle me 1 clip/cycle — budget-friendly. Post hone ke baad manifest
entry "posted" mark hota hai (posting module Part C ke agla step).
"""

import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from datetime import datetime, timedelta, timezone

import config
import httpx
from collections import Counter

import errorbox
import campaign_compliance

STATE_DIR = os.path.join(config.STATE_DIR, "clip_pipeline")
MANIFEST_PATH = os.path.join(STATE_DIR, "manifest.jsonl")
CLIPS_DIR = os.path.join("drafts", "clips")
CLIP_SECONDS = 60


def _load_manifest() -> list[dict]:
    try:
        with open(MANIFEST_PATH, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except OSError:
        return []


def _upsert_manifest(entry: dict) -> None:
    entries = _load_manifest()
    key = (entry.get("campaign"), entry.get("video_id"))
    for index, existing in enumerate(entries):
        if (existing.get("campaign"), existing.get("video_id")) == key:
            entries[index] = entry
            break
    else:
        entries.append(entry)
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
            for item in entries:
                handle.write(json.dumps(item) + "\n")
    except OSError:
        pass


def _failures_path() -> str:
    return os.path.join(STATE_DIR, "failures.jsonl")


def _load_failures() -> list[dict]:
    out = []
    try:
        with open(_failures_path(), encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    continue
    except OSError:
        pass
    return out


def _recent_failures() -> set[str]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)
    failed = set()
    for entry in _load_failures():
        video_id = entry.get("video_id")
        if not video_id:
            continue
        reason = (entry.get("reason") or "").lower()
        if "cookie" in reason or "exporting-youtube-cookies" in reason:
            # Cookie errors transient hain — Piped cookie-less fallback inhe retry karega, block mat karo
            continue
        try:
            ts = datetime.fromisoformat(str(entry.get("ts", "")).replace("Z", "+00:00"))
            if ts >= cutoff:
                failed.add(video_id)
        except (TypeError, ValueError):
            continue
    return failed


def _youtube_source(url: str) -> str:
    lowered = (url or "").lower()
    return "youtube" if "youtube.com" in lowered or "youtu.be" in lowered else ""


def _youtube_cookie_blocked() -> bool:
    if getattr(config, "YOUTUBE_COOKIES", ""):
        return False
    cutoff = datetime.now(timezone.utc) - timedelta(hours=6)
    for entry in _load_failures():
        reason = (entry.get("reason") or "").lower()
        source = str(entry.get("source") or "")
        if "cookie" not in reason or not (source == "youtube" or "youtube.com" in source or "youtu.be" in source):
            continue
        try:
            ts = datetime.fromisoformat(str(entry.get("ts", "")).replace("Z", "+00:00"))
            if ts >= cutoff:
                return True
        except (TypeError, ValueError):
            continue
    return False


def _record_failure(video_id: str, reason: str, source: str = "") -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(_failures_path(), "a", encoding="utf-8") as handle:
            handle.write(json.dumps({
                "video_id": video_id,
                "reason": reason[:200],
                "source": source,
                "ts": datetime.now(timezone.utc).isoformat(),
            }) + "\n")
    except OSError:
        pass


def _purge_failures(video_id: str) -> None:
    entries = _load_failures()
    kept = [entry for entry in entries if entry.get("video_id") != video_id]
    if len(kept) == len(entries):
        return
    try:
        with open(_failures_path(), "w", encoding="utf-8") as handle:
            for entry in kept:
                handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def _run_yt_dlp(dl_cmd: list[str]):
    result = subprocess.run(dl_cmd, capture_output=True, text=True, timeout=300)
    if result.returncode == 0 or "Requested format is not available" not in (result.stderr or ""):
        return result
    fallback_cmd = list(dl_cmd)
    fallback_cmd[fallback_cmd.index("-f") + 1] = "best"
    return subprocess.run(fallback_cmd, capture_output=True, text=True, timeout=300)


def _cookie_related_failure(result) -> bool:
    if result is None:
        return False
    detail = f"{result.stdout or ''}\n{result.stderr or ''}".lower()
    if any(
        marker in detail
        for marker in (
            "video unavailable",
            "this content isn't available",
            "this content isn’t available",
            "private video",
        )
    ):
        return False
    return any(
        marker in detail
        for marker in (
            "cookie",
            "exporting-youtube-cookies",
            "sign in to confirm",
            "confirm you’re not a bot",
            "confirm you're not a bot",
        )
    )


def _download_section(video: dict) -> str:
    start = video.get("clip_start") or "00:00:00"
    end = video.get("clip_end") or "00:02:15"
    return f"{start}-{end}"


def _source_cookies(url: str) -> str:
    lowered = (url or "").lower()
    if "instagram.com" in lowered:
        return getattr(config, "INSTAGRAM_COOKIES", "")
    return getattr(config, "YOUTUBE_COOKIES", "")


def _cookie_args(cookie_data: str) -> tuple[list[str], str]:
    if not cookie_data:
        return [], ""
    handle = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix="clip-cookies-", delete=False)
    try:
        with handle:
            handle.write(cookie_data)
        os.chmod(handle.name, 0o600)
    except Exception:
        try:
            os.remove(handle.name)
        except OSError:
            pass
        raise
    return ["--cookies", handle.name], handle.name


def _ffmpeg_bin() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def _supports_drawtext() -> bool:
    try:
        probe = subprocess.run(
            [_ffmpeg_bin(), "-hide_banner", "-filters"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        return probe.returncode == 0 and "drawtext" in probe.stdout
    except Exception:
        return False


def _drawtext_escape(text: str) -> str:
    return re.sub(r"([\\':,])", r"\\\1", text).replace("\n", " ")


def _compliance_drawtext(campaign: dict, video: dict) -> list[str]:
    if not _supports_drawtext():
        return []
    assessed = campaign_compliance.assessment(campaign)
    filters = [
        "drawtext=text='#ad':x=90:y=280:fontsize=42:fontcolor=white:box=1:boxcolor=black@0.6:enable='lt(t,4)':expansion=none"
    ]
    if assessed["watermark_text"]:
        watermark = _drawtext_escape(assessed["watermark_text"])
        filters.append(
            f"drawtext=text='{watermark}':x=90:y=350:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.4:expansion=none"
        )
    hook = " ".join(str(video.get("title") or "").split()[:8])
    if hook:
        hook = _drawtext_escape(hook)
        filters.append(
            f"drawtext=text='{hook}':x=90:y=420:fontsize=44:fontcolor=white:box=1:boxcolor=black@0.5:enable='lt(t,4)':expansion=none"
        )
    return filters


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "campaign").lower()).strip("-")[:40] or "campaign"


def _clip_entry_errors(entry: dict) -> list[str]:
    out = entry.get("out") or ""
    caption = entry.get("caption") or ""
    if not out or not os.path.exists(out):
        return ["clip file missing"]
    if not caption or not os.path.exists(caption):
        return ["caption file missing"]
    campaign = dict(entry)
    if not campaign.get("sources"):
        try:
            import campaign_radar

            current = next(
                (
                    camp for camp in campaign_radar.eligible_joined_campaigns()
                    if camp.get("brand") == entry.get("campaign")
                ),
                {},
            )
            for key in ("sources", "join_url", "rules", "description"):
                if not campaign.get(key) and current.get(key):
                    campaign[key] = current[key]
        except Exception:
            pass
    errors, _ = campaign_compliance.validate_clip(campaign, out, caption)
    return errors


def targets() -> list[dict]:
    """(campaign, ready-video) jodi — clip abhi tak nahi bani."""
    try:
        import campaign_radar
        import source_capture

        joined = campaign_radar.eligible_joined_campaigns()
        vids = [v for v in source_capture.ready_videos(limit=50)]
    except Exception:
        return []
    manifest_entries = _load_manifest()
    valid_entries = [
        m for m in manifest_entries
        if m.get("status") != "ready_to_post" or not _clip_entry_errors(m)
    ]
    manifest = {(m.get("campaign"), m.get("video_id")) for m in valid_entries}
    manifest_video_ids = {m.get("video_id") for m in valid_entries if m.get("status") in ("ready_to_post", "posted")}
    failed = _recent_failures()
    youtube_blocked = _youtube_cookie_blocked()
    joined_brands = {j.get("brand", "").lower(): j for j in joined}
    out = []
    for v in vids:
        j = joined_brands.get((v.get("campaign") or "").lower())
        if not j:
            continue
        key = (v.get("campaign"), v.get("video_id"))
        if key in manifest or v.get("video_id") in manifest_video_ids:
            continue
        url = str(v.get("url") or "")
        if youtube_blocked and ("youtube.com" in url or "youtu.be" in url):
            continue
        if v.get("video_id") in failed:
            continue
        out.append({"campaign": j, "video": v})
    return out


def _discover_skill_help(query: str, campaign: dict | None = None, video: dict | None = None, team_retry: bool = False) -> None:
    if team_retry:
        return
    if campaign is not None and video is not None:
        try:
            import asyncio

            loop = asyncio.get_running_loop()
        except RuntimeError:
            loop = None
        if loop is not None:
            import clip_team

            loop.create_task(clip_team.team_solve(query, campaign, video))
            return
    try:
        import skill_discovery

        skill_discovery.record_candidates(query, work="clip_pipeline")
    except Exception:
        pass


PIPED_DEFAULT_INSTANCES = [
    "pipedapi.ducks.party",
    "pipedapi.kavin.rocks",
    "pipedapi.adminforge.de",
    "pipedapi.leptons.xyz",
    "pipedapi.noseblock.net",
]


def _piped_instances() -> list[str]:
    configured = getattr(config, "PIPED_INSTANCES", "")
    if configured:
        return [item.strip() for item in configured.split(",") if item.strip()]
    return PIPED_DEFAULT_INSTANCES


def _youtube_video_id(url: str) -> str:
    matched = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([\w-]{6,20})", url or "")
    return matched.group(1) if matched else ""


def _piped_stream_url(payload: dict) -> str:
    candidates = []
    for stream in payload.get("videoStreams") or []:
        url = stream.get("url") or ""
        if not url or "mp4" not in str(stream.get("mimeType") or "") or stream.get("videoOnly"):
            continue
        matched = re.search(r"(\d{3,4})p", str(stream.get("quality") or ""))
        candidates.append((int(matched.group(1)) if matched else 0, url))
    candidates = [item for item in candidates if item[0] <= 1080] or candidates
    if not candidates:
        return ""
    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1]


def _piped_download(video: dict, tmp: str) -> bool:
    video_id = _youtube_video_id(video.get("url", ""))
    if not video_id:
        return False
    for instance in _piped_instances():
        try:
            response = httpx.get(f"https://{instance}/streams/{video_id}", timeout=20, follow_redirects=True)
            if response.status_code != 200:
                continue
            stream_url = _piped_stream_url(response.json())
            if not stream_url:
                continue
            with httpx.stream("GET", stream_url, timeout=120, follow_redirects=True) as stream_response:
                if stream_response.status_code != 200:
                    continue
                with open(tmp, "wb") as handle:
                    for chunk in stream_response.iter_bytes(256 * 1024):
                        handle.write(chunk)
            if os.path.exists(tmp) and os.path.getsize(tmp) > 10000:
                return True
        except Exception:
            continue
    return False


def make_clip(campaign: dict, video: dict, _team_retry: bool = False, improved: bool = False) -> dict | None:
    vid = video.get("video_id")
    if not vid:
        return None
    out_dir = os.path.join(CLIPS_DIR, _slug(campaign.get("brand", "")))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{vid}.mp4")
    caption_path = os.path.join(out_dir, f"{vid}.txt")
    if os.path.exists(out_path) and os.path.exists(caption_path):
        cached_errors, _ = campaign_compliance.validate_clip(campaign, out_path, caption_path)
        if not cached_errors:
            return {"out": out_path, "caption": caption_path, "cached": True}
    title = video.get("title") or vid
    import re as _re

    rule_tags = _re.findall(r"#\w{2,30}", f"{campaign.get('rules', '')} {campaign.get('description', '')}")
    extra_tags = " ".join(dict.fromkeys(t.lower() for t in rule_tags))[:200]
    caption = (
        f"#ad\n\n"
        f"{title}\n\n"
        f"{campaign.get('brand', '')} ke saath clip.\n"
        "#ad #clipping\n"
        f"Source: {video.get('url', '')}"
    )
    if extra_tags:
        caption += f"\n{extra_tags}"
    extras = campaign_compliance.caption_extras(campaign, caption)
    if extras:
        caption += f"\n{extras}"
    caption_errors = campaign_compliance.validate_caption(campaign, caption)
    if caption_errors:
        errorbox.record_error(
            "clip_pipeline",
            f"caption compliance fail ({vid}): {'; '.join(caption_errors)}",
            heal="campaign rules/caption fix karo",
        )
        _discover_skill_help("clip caption compliance fail", campaign, video, _team_retry)
        return None
    with open(caption_path, "w", encoding="utf-8") as handle:
        handle.write(caption)
    tmp = os.path.join(tempfile.gettempdir(), f"dl_{vid}.mp4")
    section = _download_section(video)
    dl_cmd = [
        "yt-dlp",
        "-f",
        "best[height<=1080][ext=mp4]/best[height<=1080]/best",
        "--download-sections",
        f"*{section}",
        "--force-keyframes-at-cuts",
        "-o",
        tmp,
        "--no-playlist",
        "--quiet",
        video["url"],
    ]
    cookie_path = ""
    result = None
    full_download = False
    try:
        cookie_args, cookie_path = _cookie_args(_source_cookies(video.get("url", "")))
        public_dl_cmd = list(dl_cmd)
        if cookie_args:
            dl_cmd[1:1] = cookie_args
        result = _run_yt_dlp(dl_cmd)
        if (
            cookie_args
            and result is not None
            and result.returncode != 0
            and _youtube_source(video.get("url", ""))
            and _cookie_related_failure(result)
        ):
            try:
                if os.path.exists(tmp):
                    os.remove(tmp)
            except OSError:
                pass
            result = _run_yt_dlp(public_dl_cmd)
    except (OSError, subprocess.SubprocessError):
        result = None
    finally:
        if cookie_path:
            try:
                os.remove(cookie_path)
            except OSError:
                pass
    if result is None or result.returncode != 0 or not os.path.exists(tmp):
        actual = tmp if os.path.exists(tmp) else None
        if not actual:
            for suffix in (".mp4", ".mkv", ".webm"):
                guess = tempfile.gettempdir() + f"/dl_{vid}{suffix}"
                if os.path.exists(guess):
                    actual = guess
                    break
        if actual:
            tmp = actual
        elif _piped_download(video, tmp):
            full_download = True
        else:
            detail = result.stderr[-120:] if result is not None else "yt-dlp unavailable; Piped bhi fail"
            _record_failure(vid, detail, source=_youtube_source(video.get("url", "")))
            errorbox.record_error(
                "clip_pipeline",
                f"download fail ({vid}): {detail}",
                heal="Piped fallback bhi fail; agle cycle me dobara try hoga",
            )
            _discover_skill_help("yt-dlp download fail", campaign, video, _team_retry)
            return None
    base_filter = "scale=1080:1920:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    drawtext = _compliance_drawtext(campaign, video)
    video_filter = ("deinterlace,hqdn3d," if improved else "") + base_filter + ("," + ",".join(drawtext) if drawtext else "")
    cut_cmd = [
        _ffmpeg_bin(),
        "-y",
    ]
    if full_download:
        cut_cmd += ["-ss", section.split("-")[0]]
    cut_cmd += [
        "-i",
        tmp,
        "-t",
        str(CLIP_SECONDS),
        "-vf",
        video_filter,
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "18",
        "-c:a",
        "aac",
        "-b:a",
        "96k",
        "-movflags",
        "+faststart",
        out_path,
    ]
    cut = subprocess.run(cut_cmd, capture_output=True, text=True, timeout=300)
    warnings = []
    if cut.returncode != 0 and (drawtext or improved):
        warnings.append("drawtext/glitch filter fail; safer re-encode try hua")
        cut_cmd[cut_cmd.index("-vf") + 1] = base_filter
        cut = subprocess.run(cut_cmd, capture_output=True, text=True, timeout=300)
    try:
        os.remove(tmp)
    except OSError:
        pass
    if cut.returncode != 0 or not os.path.exists(out_path):
        errorbox.record_error(
            "clip_pipeline",
            f"ffmpeg cut fail ({vid}): {cut.stderr[-120:]}",
            heal="agle cycle me dobara try hoga",
        )
        _discover_skill_help("ffmpeg cut fail", campaign, video, _team_retry)
        return None
    clip_errors, clip_warnings = campaign_compliance.validate_clip(campaign, out_path, caption_path)
    warnings.extend(clip_warnings)
    if clip_errors:
        errorbox.record_error(
            "clip_pipeline",
            f"clip QA fail ({vid}): {'; '.join(clip_errors)}",
            heal="clip settings/QA fix karo",
        )
        return None
    _purge_failures(vid)
    return {"out": out_path, "caption": caption_path, "cached": False, "warnings": warnings}


def ready_clips(limit: int | None = 10) -> list[dict]:
    if limit is not None and limit <= 0:
        return []
    out = []
    for m in reversed(_load_manifest()):
        if m.get("status") == "ready_to_post" and not _clip_entry_errors(m):
            out.append(m)
            if limit is not None and len(out) >= limit:
                break
    return out


def mark_posted(campaign: str, video_id: str) -> None:
    entries = _load_manifest()
    changed = False
    for m in entries:
        if m.get("campaign") == campaign and m.get("video_id") == video_id and m.get("status") == "ready_to_post":
            m["status"] = "posted"
            m["posted_ts"] = datetime.now(timezone.utc).isoformat()
            changed = True
    if changed:
        try:
            os.makedirs(STATE_DIR, exist_ok=True)
            with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
                for m in entries:
                    handle.write(json.dumps(m) + "\n")
        except OSError:
            pass


def reject_clip(campaign: str, video_id: str, reason: str = "") -> bool:
    entries = _load_manifest()
    removed = []
    kept = []
    for entry in entries:
        if (
            entry.get("campaign") == campaign
            and entry.get("video_id") == video_id
            and entry.get("status") == "ready_to_post"
        ):
            removed.append(entry)
        else:
            kept.append(entry)
    if not removed:
        return False
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
            for entry in kept:
                handle.write(json.dumps(entry) + "\n")
    except OSError:
        return False
    clips_root = os.path.abspath(CLIPS_DIR)
    for entry in removed:
        for key in ("out", "caption"):
            path = entry.get(key) or ""
            if not path:
                continue
            try:
                absolute = os.path.abspath(path)
                if os.path.commonpath((clips_root, absolute)) != clips_root:
                    continue
                if os.path.isfile(absolute):
                    os.remove(absolute)
            except (OSError, ValueError):
                continue
    if reason:
        errorbox.record_event("clip_rejected", "clip_pipeline", f"{campaign}/{video_id}: {reason[:160]}")
    return True


def run_once(max_clips: int = 1, preferred_brand: str = "", max_attempts: int = 3, improved: bool = False) -> dict:
    tg = targets()
    if preferred_brand:
        preferred = [t for t in tg if t["campaign"].get("brand", "").lower() == preferred_brand.lower()]
        tg = preferred if preferred else []
    clip_counts = Counter(
        m.get("campaign") for m in _load_manifest() if m.get("status") in ("ready_to_post", "posted")
    )
    tg.sort(key=lambda t: clip_counts.get(t["campaign"].get("brand", ""), 0))
    made = 0
    attempts = 0
    details = []
    manifest_keys = {
        (m.get("campaign"), m.get("video_id"))
        for m in _load_manifest()
    }
    for t in tg:
        if made >= max_clips or attempts >= max_attempts:
            break
        attempts += 1
        start = time.monotonic()
        if improved:
            result = make_clip(t["campaign"], t["video"], improved=True)
        else:
            result = make_clip(t["campaign"], t["video"])
        if not result:
            continue
        key = (t["campaign"].get("brand", ""), t["video"].get("video_id", ""))
        if result.get("cached") and key in manifest_keys:
            continue
        made += 1
        import re as _re2

        rule_tags = _re2.findall(r"#\w{2,30}", f"{t['campaign'].get('rules', '')} {t['campaign'].get('description', '')}")
        entry = {
            "campaign": t["campaign"].get("brand", ""),
            "brand_title": t["campaign"].get("title", ""),
            "video_id": t["video"].get("video_id", ""),
            "title": t["video"].get("title", ""),
            "url": t["video"].get("url", ""),
            "join_url": t["campaign"].get("join_url", ""),
            "ppsy_url": t["campaign"].get("ppsy_url", ""),
            "quality_check_url": t["campaign"].get("quality_check_url", ""),
            "sources": t["campaign"].get("sources", []),
            "rules": t["campaign"].get("rules", ""),
            "description": t["campaign"].get("description", ""),
            "rate": t["campaign"].get("rate", ""),
            "score": t["campaign"].get("score"),
            "platforms": t["campaign"].get("platforms", []),
            "tags": rule_tags,
            "warnings": result.get("warnings", []),
            "out": result["out"],
            "caption": result["caption"],
            "status": "ready_to_post",
            "took_s": round(time.monotonic() - start, 1),
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        _upsert_manifest(entry)
        manifest_keys.add(key)
        details.append(f"{t['campaign'].get('brand', '')}: {t['video'].get('title', '')[:40]}")
        errorbox.record_event("clip_ready", "clip_pipeline", f"{t['video'].get('title', '')[:60]} ready ({result['out']})")
        try:
            import router as router_mod

            router_mod.send_lane("clips", f"🎬 CLIP READY — {t['campaign'].get('brand', '?')}: {t['video'].get('title', '')[:60]}", fallback_chat=os.environ.get("CHAT_ID", ""))
        except Exception:
            pass

    state = {
        "last_run": datetime.now(timezone.utc).isoformat(),
        "targets": len(tg),
        "made": made,
        "attempts": attempts,
        "details": details,
    }
    if not preferred_brand:
        try:
            os.makedirs(STATE_DIR, exist_ok=True)
            with open(os.path.join(STATE_DIR, "state.json"), "w", encoding="utf-8") as handle:
                json.dump(state, handle)
        except OSError:
            pass
    return state

"""CLIP PIPELINE — Part C ka engine.

Joined campaigns ke ready source videos se clips banata hai:
  yt-dlp (partial download, 30s-2min section) → ffmpeg center-crop 9:16 →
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
from datetime import datetime, timezone

import config

import errorbox

STATE_DIR = os.path.join(config.STATE_DIR, "clip_pipeline")
MANIFEST_PATH = os.path.join(STATE_DIR, "manifest.jsonl")
CLIPS_DIR = os.path.join("drafts", "clips")
DL_SECTION = "00:00:30-00:02:15"
CLIP_SECONDS = 60


def _load_manifest() -> list[dict]:
    try:
        with open(MANIFEST_PATH, encoding="utf-8") as handle:
            return [json.loads(ln) for ln in handle if ln.strip()]
    except OSError:
        return []


def _append_manifest(entry: dict) -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(MANIFEST_PATH, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def _ffmpeg_bin() -> str:
    found = shutil.which("ffmpeg")
    if found:
        return found
    try:
        import imageio_ffmpeg

        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return "ffmpeg"


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "campaign").lower()).strip("-")[:40] or "campaign"


def targets() -> list[dict]:
    """(campaign, ready-video) jodi — clip abhi tak nahi bani."""
    try:
        import campaign_radar
        import source_capture

        joined = campaign_radar.joined_campaigns()
        vids = [v for v in source_capture.ready_videos(limit=50)]
    except Exception:
        return []
    manifest = {(m.get("campaign"), m.get("video_id")) for m in _load_manifest()}
    joined_brands = {j.get("brand", "").lower(): j for j in joined}
    out = []
    for v in vids:
        j = joined_brands.get((v.get("campaign") or "").lower())
        if not j:
            continue
        key = (v.get("campaign"), v.get("video_id"))
        if key in manifest:
            continue
        out.append({"campaign": j, "video": v})
    return out


def make_clip(campaign: dict, video: dict) -> dict | None:
    vid = video.get("video_id")
    if not vid:
        return None
    out_dir = os.path.join(CLIPS_DIR, _slug(campaign.get("brand", "")))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{vid}.mp4")
    caption_path = os.path.join(out_dir, f"{vid}.txt")
    if os.path.exists(out_path) and os.path.exists(caption_path):
        return {"out": out_path, "caption": caption_path, "cached": True}
    tmp = os.path.join(tempfile.gettempdir(), f"dl_{vid}.mp4")
    dl_cmd = [
        "yt-dlp",
        "-f",
        "best[height<=720][ext=mp4]/best[height<=720]/best",
        "--download-sections",
        f"*{DL_SECTION}",
        "--force-keyframes-at-cuts",
        "-o",
        tmp,
        "--no-playlist",
        "--quiet",
        video["url"],
    ]
    result = subprocess.run(dl_cmd, capture_output=True, text=True, timeout=300)
    if result.returncode != 0 or not os.path.exists(tmp):
        actual = tmp if os.path.exists(tmp) else None
        if not actual:
            for suffix in (".mp4", ".mkv", ".webm"):
                guess = tempfile.gettempdir() + f"/dl_{vid}{suffix}"
                if os.path.exists(guess):
                    actual = guess
                    break
        if not actual:
            errorbox.record_error(
                "clip_pipeline",
                f"download fail ({vid}): {result.stderr[-120:]}",
                heal="agle cycle me dobara try hoga",
            )
            return None
        tmp = actual
    cut = subprocess.run(
        [
            _ffmpeg_bin(),
            "-y",
            "-i",
            tmp,
            "-t",
            str(CLIP_SECONDS),
            "-vf",
            "crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "26",
            "-c:a",
            "aac",
            "-b:a",
            "96k",
            "-movflags",
            "+faststart",
            out_path,
        ],
        capture_output=True,
        text=True,
        timeout=300,
    )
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
        return None
    title = video.get("title") or vid
    import re as _re

    rule_tags = _re.findall(r"#\w{2,30}", f"{campaign.get('rules', '')} {campaign.get('description', '')}")
    extra_tags = " ".join(dict.fromkeys(t.lower() for t in rule_tags))[:200]
    caption = (
        f"{title}\n\n"
        f"{campaign.get('brand', '')} ke saath clip.\n"
        "#ad #clipping\n"
        f"Source: {video.get('url', '')}"
    )
    if extra_tags:
        caption += f"\n{extra_tags}"
    with open(caption_path, "w", encoding="utf-8") as handle:
        handle.write(caption)
    return {"out": out_path, "caption": caption_path, "cached": False}


def _clip_alarm_id(campaign: str, video_id: str) -> str:
    return f"clip-ready:{campaign}:{video_id}"


def ready_clips(limit: int = 10) -> list[dict]:
    out = []
    for m in reversed(_load_manifest()):
        if m.get("status") == "ready_to_post":
            out.append(m)
            if len(out) >= limit:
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
            import alarm

            alarm.stop_alarm(_clip_alarm_id(campaign, video_id))
        except Exception:
            pass
        try:
            os.makedirs(STATE_DIR, exist_ok=True)
            with open(MANIFEST_PATH, "w", encoding="utf-8") as handle:
                for m in entries:
                    handle.write(json.dumps(m) + "\n")
        except OSError:
            pass


def run_once(max_clips: int = 1, preferred_brand: str = "") -> dict:
    tg = targets()
    if preferred_brand:
        preferred = [t for t in tg if t["campaign"].get("brand", "").lower() == preferred_brand.lower()]
        tg = preferred if preferred else []
    made = 0
    details = []
    for t in tg:
        if made >= max_clips:
            break
        start = time.monotonic()
        result = make_clip(t["campaign"], t["video"])
        if not result:
            continue
        made += 1
        import re as _re2

        rule_tags = _re2.findall(r"#\w{2,30}", f"{t['campaign'].get('rules', '')} {t['campaign'].get('description', '')}")
        _append_manifest({
            "campaign": t["campaign"].get("brand", ""),
            "brand_title": t["campaign"].get("title", ""),
            "video_id": t["video"].get("video_id", ""),
            "title": t["video"].get("title", ""),
            "url": t["video"].get("url", ""),
            "raw_url": t["video"].get("raw_url", ""),
            "join_url": t["campaign"].get("join_url", ""),
            "platforms": t["campaign"].get("platforms", []),
            "tags": rule_tags,
            "out": result["out"],
            "caption": result["caption"],
            "status": "ready_to_post",
            "took_s": round(time.monotonic() - start, 1),
            "ts": datetime.now(timezone.utc).isoformat(),
        })
        details.append(f"{t['campaign'].get('brand', '')}: {t['video'].get('title', '')[:40]}")
        errorbox.record_event("clip_ready", "clip_pipeline", f"{t['video'].get('title', '')[:60]} ready ({result['out']})")
        try:
            import router as router_mod

            router_mod.send_lane("clips", f"🎬 CLIP READY — {t['campaign'].get('brand', '?')}: {t['video'].get('title', '')[:60]}", fallback_chat=os.environ.get("CHAT_ID", ""))
        except Exception:
            pass
        try:
            import alarm

            alarm.raise_alarm(
                _clip_alarm_id(t["campaign"].get("brand", ""), t["video"].get("video_id", "")),
                f"🎬 CLIP READY — {t['campaign'].get('brand', '?')}\n{t['video'].get('title', '')}",
                interval_min=5,
            )
        except Exception:
            pass

    state = {
        "last_run": datetime.now(timezone.utc).isoformat(),
        "targets": len(tg),
        "made": made,
        "details": details,
    }
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(os.path.join(STATE_DIR, "state.json"), "w", encoding="utf-8") as handle:
            json.dump(state, handle)
    except OSError:
        pass
    return state

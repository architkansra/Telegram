import os
import time

import httpx

POLL_SECONDS = 10
TASK_TIMEOUT_SECONDS = 1800


def _seconds(value):
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    parts = text.split(":")
    try:
        if len(parts) == 3:
            hours, minutes, seconds = parts
            return int(hours) * 3600 + int(minutes) * 60 + float(seconds)
        if len(parts) == 2:
            minutes, seconds = parts
            return int(minutes) * 60 + float(seconds)
        return float(text)
    except ValueError:
        return None


def _record(message: str) -> None:
    try:
        import errorbox

        errorbox.record_error(
            "supoclip_client",
            message,
            heal="SUPOCLIP_API_URL/SUPOCLIP_API_KEY check karo ya current pipeline fallback",
        )
    except Exception:
        pass


def make_clip(video: dict, out_path: str) -> str | None:
    api_url = os.getenv("SUPOCLIP_API_URL", "").strip().rstrip("/")
    api_key = os.getenv("SUPOCLIP_API_KEY", "").strip()
    if not api_url or not api_key:
        return None
    if video.get("kind") not in ("youtube", "twitch", "kick"):
        return None
    source = {"url": video.get("url") or ""}
    if not source["url"]:
        return None
    start = _seconds(video.get("clip_start"))
    end = _seconds(video.get("clip_end"))
    if start is not None:
        source["start_seconds"] = start
    if end is not None:
        source["end_seconds"] = end
    headers = {"Authorization": f"Bearer {api_key}"}
    try:
        with httpx.Client(timeout=120, follow_redirects=True, headers=headers) as client:
            created = client.post(
                f"{api_url}/tasks/",
                json={"source": source, "output_format": "vertical", "add_subtitles": True},
            )
            if created.status_code not in (200, 201, 202):
                _record(f"create task fail ({created.status_code}): {created.text[:120]}")
                return None
            task_id = created.json().get("task_id")
            if not task_id:
                _record("create task response me task_id nahi")
                return None
            deadline = time.monotonic() + TASK_TIMEOUT_SECONDS
            while time.monotonic() < deadline:
                task_response = client.get(f"{api_url}/tasks/{task_id}", params={"include_clips": "0"})
                if task_response.status_code != 200:
                    _record(f"task poll fail ({task_response.status_code})")
                    return None
                status = task_response.json().get("status")
                if status == "completed":
                    break
                if status in ("error", "cancelled", "canceled", "failed"):
                    _record(f"task {status}: {task_response.text[:120]}")
                    return None
                time.sleep(POLL_SECONDS)
            else:
                _record("task timeout")
                return None
            clips_response = client.get(f"{api_url}/tasks/{task_id}/clips")
            if clips_response.status_code != 200:
                _record(f"clips fail ({clips_response.status_code})")
                return None
            clips = clips_response.json().get("clips") or []
            if not clips:
                _record("SupoClip se koi clip nahi bana")
                return None
            clip = clips[0]
            clip_id = clip.get("id") or clip.get("clip_id")
            if not clip_id:
                _record("clip id nahi mila")
                return None
            exported = client.get(
                f"{api_url}/tasks/{task_id}/clips/{clip_id}/export",
                params={"preset": "shorts"},
                timeout=600,
            )
            if exported.status_code != 200:
                _record(f"export fail ({exported.status_code}): {exported.text[:120]}")
                return None
            with open(out_path, "wb") as handle:
                handle.write(exported.content)
            return out_path
    except Exception as exc:
        _record(f"{type(exc).__name__}: {str(exc)[:120]}")
        return None

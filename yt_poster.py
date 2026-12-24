"""YT POSTER — YouTube Shorts auto-post (official YouTube Data API v3).

Phases:
  1. verify()  — refresh token valid? channel mila? (dry-run pe bhi chalta hai)
  2. dry_run() — ready clip dikha ke bata de kya post hota — PUBLISH SKIP
  3. post_video() — real upload (sirf YT_DRY_RUN=false hone pe)

Token lifecycle: YT_REFRESH_TOKEN (permanent, OAuth Playground se, apne
Web client se bana) → har baar refresh_token grant se 1h access token
→ koi cache nahi chahiye, koi expire tension nahi.
"""

import json
import os

import httpx

import config
import campaign_compliance

TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos"
API_URL = "https://www.googleapis.com/youtube/v3"
TIMEOUT = 60


def _client_id() -> str:
    return os.environ.get("YT_CLIENT_ID", "")


def _client_secret() -> str:
    return os.environ.get("YT_CLIENT_SECRET", "")


def _refresh_token() -> str:
    return os.environ.get("YT_REFRESH_TOKEN", "")


def dry_run() -> bool:
    return os.environ.get("YT_DRY_RUN", "true").lower() in ("1", "true", "yes")


async def access_token(client: httpx.AsyncClient) -> str:
    if not (_client_id() and _client_secret() and _refresh_token()):
        return ""
    try:
        response = await client.post(
            TOKEN_URL,
            data={
                "client_id": _client_id(),
                "client_secret": _client_secret(),
                "refresh_token": _refresh_token(),
                "grant_type": "refresh_token",
            },
            timeout=TIMEOUT,
        )
        return response.json().get("access_token", "")
    except Exception:
        return ""


async def verify() -> dict:
    import errorbox
    import router

    result = {"ok": False}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        tok = await access_token(client)
        if not tok:
            result["error"] = "YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN missing ya invalid"
            _report(result)
            return result
        try:
            me = await client.get(
                f"{API_URL}/channels",
                params={"part": "snippet,statistics,status", "mine": "true"},
                headers={"Authorization": f"Bearer {tok}"},
            )
            data = me.json()
            if data.get("error"):
                result["error"] = data["error"].get("message", "?")[:160]
                _report(result)
                return result
            items = data.get("items", [])
            if not items:
                result["error"] = "is Google account se koi YouTube channel linked nahi mila"
                _report(result)
                return result
            ch = items[0]
            result["ok"] = True
            result["channel"] = ch.get("snippet", {}).get("title", "?")
            result["channel_id"] = ch.get("id", "")
            result["subs"] = ch.get("statistics", {}).get("subscriberCount", "?")
            result["videos"] = ch.get("statistics", {}).get("videoCount", "?")
        except Exception as exc:
            result["error"] = f"{type(exc).__name__}: {exc}"[:160]
    _report(result)
    return result


def _report(result: dict) -> None:
    import errorbox
    import router

    if result.get("ok"):
        text = (
            "✅ YT TOKEN VERIFIED\n"
            f"📺 {result.get('channel')} (id {result.get('channel_id')})\n"
            f"👥 subs: {result.get('subs')} · videos: {result.get('videos')}\n"
            f"{'🧪 DRY-RUN — koi real post NAHI hoga' if dry_run() else '🚀 REAL POSTING ON'}"
        )
        errorbox.record_event("yt_verify_ok", "yt_poster", f"{result.get('channel')} verified")
    else:
        text = "❌ YT TOKEN FAIL\n" + f"🔎 {result.get('error', '?')[:250]}"
        errorbox.record_error(
            "yt_poster",
            f"verify fail: {result.get('error', '?')[:140]}",
            heal="refresh token/client creds re-check — agli run me dobara",
        )
    try:
        router.send_lane("manual", text, fallback_chat=os.environ.get("CHAT_ID", ""))
    except Exception:
        pass


async def dry_run_report() -> dict:
    import clip_pipeline
    import router

    clips = clip_pipeline.ready_clips(3)
    if not clips:
        return {"clips": 0}
    lines = ["🧪 YT DRY-RUN — REAL POST NAHI HOGA", ""]
    for c in clips:
        lines.append(f"🎬 [{c.get('campaign')}] {c.get('title', '')[:50]}")
        lines.append(f"   📁 {c.get('out')}")
    lines.append("")
    lines.append("Real post ke liye bolna: YT_DRY_RUN=false karna hai")
    try:
        router.send_lane("clips", "\n".join(lines), fallback_chat=os.environ.get("CHAT_ID", ""))
    except Exception:
        pass
    return {"clips": len(clips)}


async def post_video(clip: dict) -> bool:
    """REAL upload — sirf YT_DRY_RUN=false pe call hoga."""
    import clip_pipeline
    import errorbox
    import router

    if dry_run():
        return False
    plats = [str(p).lower() for p in (clip.get("platforms") or [])]
    if plats and not any("youtube" in p or p in ("yt", "shorts") for p in plats):
        errorbox.record_error(
            "yt_poster",
            f"skip: campaign {clip.get('campaign', '?')} platforms={plats} — YouTube allowed nahi",
            heal="campaign rules follow — sirf allowed platforms pe post",
        )
        return False
    path = clip.get("out", "")
    if not path or not os.path.exists(path):
        errorbox.record_error("yt_poster", "post skip: clip file missing", heal="pehle clip banao")
        return False
    caption = open(clip["caption"], encoding="utf-8").read() if clip.get("caption") and os.path.exists(clip["caption"]) else ""
    caption_errors = campaign_compliance.validate_caption(clip, caption)
    if caption_errors:
        errorbox.record_error(
            "yt_poster",
            f"caption compliance fail: {'; '.join(caption_errors)}",
            heal="campaign rules/caption fix karo",
        )
        return False
    title = (clip.get("title") or clip.get("campaign") or "Short")[:95]
    body = {
        "snippet": {"title": title, "description": caption[:4900], "categoryId": "24", "tags": ["shorts", "clips"]},
        "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False},
    }
    try:
        async with httpx.AsyncClient(timeout=600) as client:
            tok = await access_token(client)
            if not tok:
                raise RuntimeError("access token nahi bana")
            init = await client.post(
                f"{UPLOAD_URL}?uploadType=resumable&part=snippet,status",
                headers={
                    "Authorization": f"Bearer {tok}",
                    "X-Upload-Content-Type": "video/mp4",
                    "X-Upload-Content-Length": str(os.path.getsize(path)),
                },
                json=body,
            )
            upload_uri = init.headers.get("location", "")
            if not upload_uri:
                raise RuntimeError(f"resumable init fail: {init.status_code} {init.text[:120]}")
            with open(path, "rb") as handle:
                put = await client.put(upload_uri, content=handle.read(), headers={"Content-Type": "video/mp4"})
            vdata = put.json()
            if put.status_code not in (200, 201) or vdata.get("error"):
                raise RuntimeError(vdata.get("error", {}).get("message", f"upload fail {put.status_code}")[:160])
            video_id = vdata.get("id", "")
        clip["last_link"] = f"https://youtube.com/shorts/{video_id}"
        clip_pipeline.mark_posted(clip.get("campaign", ""), clip.get("video_id", ""))
        errorbox.record_event("posted", "yt_poster", f"Short posted: {title[:60]}")
        import campaign_alarm

        campaign_alarm.posted_alarm(
            clip.get("campaign", ""), "youtube", f"https://youtube.com/shorts/{video_id}",
            title=title, join_url=clip.get("join_url", ""),
            quality_check_url=clip.get("ppsy_url") or clip.get("quality_check_url") or "",
        )
        return True
    except Exception as exc:
        errorbox.record_error("yt_poster", f"post fail: {type(exc).__name__}: {str(exc)[:140]}", heal="agli cycle me retry")
        return False

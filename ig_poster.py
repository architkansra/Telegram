"""IG POSTER — Instagram Reels auto-post (official Graph API).

Phases:
  1. verify()  — token valid? publish permission? IG user id? (dry-run pe bhi chalta hai)
  2. dry_run() — ready clip dikha ke bata de kya post hota — PUBLISH SKIP
  3. post_reel() — real posting (sirf IG_DRY_RUN=false hone pe)

Token lifecycle: Explorer token short-lived (~1-2h) → app creds se long-lived
(60 din) exchange → state/ig_token.enc me encrypted cache (pinterest wala
pattern) → har run pe refresh attempt.
"""

import base64
import hashlib
import json
import os
from datetime import datetime, timezone
from urllib.parse import quote

import httpx

import config
import campaign_compliance

GRAPH = "https://graph.facebook.com/v21.0"
ENC_PATH = os.path.join(config.STATE_DIR, "ig_token.enc")
TIMEOUT = 30


def _app_id() -> str:
    return os.environ.get("IG_APP_ID", "")


def _app_secret() -> str:
    return os.environ.get("IG_APP_SECRET", "")


def _short_token() -> str:
    return os.environ.get("IG_ACCESS_TOKEN", "")


def _crypt_key() -> str:
    return os.environ.get("IG_CRYPT_KEY", "") or os.environ.get("PINTEREST_CRYPT_KEY", "")


def _token_fingerprint(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def _crypt(data: bytes, key: str) -> bytes:
    stream = b""
    counter = 0
    while len(stream) < len(data):
        stream += hashlib.sha256(f"{key}:{counter}".encode()).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(data, stream))


def _load_cached() -> dict:
    if os.path.exists(ENC_PATH) and _crypt_key():
        try:
            blob = base64.b64decode(open(ENC_PATH).read())
            return json.loads(_crypt(blob, _crypt_key()).decode())
        except Exception:
            return {}
    return {}


def _save_cached(data: dict) -> bool:
    if not _crypt_key():
        return False
    try:
        os.makedirs(config.STATE_DIR, exist_ok=True)
        blob = base64.b64encode(_crypt(json.dumps(data).encode(), _crypt_key())).decode()
        with open(ENC_PATH, "w") as handle:
            handle.write(blob)
        return True
    except OSError:
        return False


def _working_token() -> str:
    cached = _load_cached()
    long_lived = cached.get("long_lived", "")
    short = _short_token()
    if long_lived and short:
        if cached.get("short_sha256") == _token_fingerprint(short):
            return long_lived
        return short
    return long_lived or short


def _public_video_url(clip: dict) -> str:
    if clip.get("raw_url"):
        return str(clip["raw_url"])
    out = str(clip.get("out") or "").replace(os.sep, "/").lstrip("/")
    repo = config.GITHUB_REPO
    if out and repo and "/" in repo and os.path.exists(out):
        owner, name = repo.split("/", 1)
        return f"https://{owner}.github.io/{name}/{quote(out, safe='/')}"
    return str(clip.get("url") or "")


def dry_run() -> bool:
    return os.environ.get("IG_DRY_RUN", "true").lower() in ("1", "true", "yes")


async def _g(client: httpx.AsyncClient, path: str, **params) -> dict:
    params["access_token"] = _working_token()
    try:
        response = await client.get(f"{GRAPH}/{path}", params=params, timeout=TIMEOUT)
        return response.json()
    except Exception as exc:
        return {"error": {"message": f"{type(exc).__name__}: {exc}"}}


async def exchange_long_lived() -> str:
    if not (_app_id() and _app_secret() and _short_token()):
        return ""
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            response = await client.get(
                f"{GRAPH}/oauth/access_token",
                params={
                    "grant_type": "fb_exchange_token",
                    "client_id": _app_id(),
                    "client_secret": _app_secret(),
                    "fb_exchange_token": _short_token(),
                },
            )
            data = response.json()
            return data.get("access_token", "")
    except Exception:
        return ""


async def verify() -> dict:
    import errorbox
    import router

    short = _short_token()
    working = _working_token()
    result = {"ok": False, "token_source": "short" if short and working == short else "cached"}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        me = await _g(client, "me", fields="id,name")
        if me.get("error"):
            result["error"] = me["error"].get("message", "?")[:160]
            _report(result)
            return result
        result["fb_name"] = me.get("name", "?")
        accounts = await _g(client, "me/accounts", fields="id,name,instagram_business_account")
        ig_id = ""
        page_names = []
        for page in accounts.get("data", []):
            page_names.append(page.get("name", "?"))
            ig = page.get("instagram_business_account") or {}
            if ig.get("id"):
                ig_id = ig["id"]
                result["fb_page"] = page.get("name", "")
                break
        result["pages_found"] = page_names
        if accounts.get("error"):
            result["pages_error"] = accounts["error"].get("message", "?")[:160]
        if not ig_id:
            if page_names:
                reason = f"pages mile: {page_names} — inme se kisi se IG Business linked nahi"
            else:
                reason = "token me koi FB page nahi aaya — pages_show_list scope ya Page opt-in missing"
            if accounts.get("error"):
                reason += f" | API error: {accounts['error'].get('message', '?')[:120]}"
            result["error"] = f"kisi FB page se IG Business account linked nahi mila ({reason})"
            _report(result)
            return result
        result["ig_user_id"] = ig_id
        ig = await _g(client, ig_id, fields="username,media_count")
        result["ig_username"] = ig.get("username", "?")
        perms = await _g(client, "me/permissions")
        granted = {p.get("permission") for p in perms.get("data", []) if p.get("status") == "granted"}
        result["has_publish"] = "instagram_content_publish" in granted
        missing = {"instagram_content_publish", "instagram_basic", "pages_show_list"} - granted
        if missing:
            result["missing_perms"] = sorted(missing)
    if not result["has_publish"]:
        result["error"] = f"publish permission missing: {result.get('missing_perms')}"
    if result.get("ok", False) or (not result.get("error") and result.get("has_publish")):
        result["ok"] = True
        cache = _load_cached()
        cache["ig_user_id"] = ig_id
        cache["ig_username"] = ig.get("username", "")
        fresh = await exchange_long_lived()
        if fresh:
            cache["long_lived"] = fresh
            cache["short_sha256"] = _token_fingerprint(_short_token())
            cache["refreshed"] = datetime.now(timezone.utc).isoformat()
        saved = _save_cached(cache)
        if fresh:
            result["token_source"] = "long-lived-60d" if saved else "long-lived (cache save fail)"
        _report(result)
    else:
        _report(result)
    return result


def _report(result: dict) -> None:
    import errorbox
    import router

    if result.get("ok"):
        text = (
            "✅ IG TOKEN VERIFIED\n"
            f"📱 @{result.get('ig_username')} (id {result.get('ig_user_id')})\n"
            f"🔑 token: {result.get('token_source')}\n"
            f"📣 publish permission: {'HAAN' if result.get('has_publish') else 'NAHI'}\n"
            f"{'🧪 DRY-RUN — koi real post NAHI hoga' if dry_run() else '🚀 REAL POSTING ON'}"
        )
        errorbox.record_event("ig_verify_ok", "ig_poster", f"@{result.get('ig_username')} verified")
    else:
        text = "❌ IG TOKEN FAIL\n" + f"🔎 {result.get('error', '?')[:250]}"
        errorbox.record_error(
            "ig_poster",
            f"verify fail: {result.get('error', '?')[:140]}",
            heal="token regenerate ya permissions re-check — agli run me dobara",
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
    lines = ["🧪 IG DRY-RUN — REAL POST NAHI HOGA", ""]
    for c in clips:
        lines.append(f"🎬 [{c.get('campaign')}] {c.get('title', '')[:50]}")
        lines.append(f"   📁 {c.get('out')}")
    lines.append("")
    lines.append("Real post ke liye bolna: IG_DRY_RUN=false karna hai")
    try:
        router.send_lane("clips", "\n".join(lines), fallback_chat=os.environ.get("CHAT_ID", ""))
    except Exception:
        pass
    return {"clips": len(clips)}


async def post_reel(clip: dict) -> bool:
    """REAL post — sirf IG_DRY_RUN=false pe call hoga."""
    import clip_pipeline
    import errorbox
    import router

    if dry_run():
        return False
    plats = [str(p).lower() for p in (clip.get("platforms") or [])]
    if plats and not any("instagram" in p or p in ("ig", "reels") for p in plats):
        errorbox.record_error(
            "ig_poster",
            f"skip: campaign {clip.get('campaign', '?')} platforms={plats} — IG allowed nahi",
            heal="campaign rules follow — sirf allowed platforms pe post",
        )
        return False
    video_url = _public_video_url(clip)
    caption = open(clip["caption"], encoding="utf-8").read() if clip.get("caption") and os.path.exists(clip["caption"]) else ""
    caption_errors = campaign_compliance.validate_caption(clip, caption)
    if caption_errors:
        errorbox.record_error(
            "ig_poster",
            f"caption compliance fail: {'; '.join(caption_errors)}",
            heal="campaign rules/caption fix karo",
        )
        return False
    if not video_url:
        errorbox.record_error("ig_poster", "post skip: public video URL missing", heal="clip file ya source URL check karo")
        return False
    ig_id = _load_cached().get("ig_user_id") or ""
    if not ig_id:
        verification = await verify()
        ig_id = verification.get("ig_user_id", "") if verification.get("ok") else ""
    if not ig_id:
        errorbox.record_error("ig_poster", "post skip: ig_user_id missing", heal="IG token/pages verify karke dobara try karo")
        return False
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            create = await client.post(
                f"{GRAPH}/{ig_id}/media",
                data={"media_type": "REELS", "video_url": video_url, "caption": caption[:2100],
                      "access_token": _working_token()},
            )
            cdata = create.json()
            if cdata.get("error"):
                raise RuntimeError(cdata["error"].get("message", "?")[:160])
            creation_id = cdata.get("id", "")
            for _ in range(10):
                status = await _g(client, creation_id, fields="status_code")
                if status.get("status_code") in ("FINISHED", "ERROR"):
                    break
                import asyncio

                await asyncio.sleep(10)
            publish = await client.post(
                f"{GRAPH}/{ig_id}/media_publish",
                data={"creation_id": creation_id, "access_token": _working_token()},
            )
            pdata = publish.json()
            if pdata.get("error"):
                raise RuntimeError(pdata["error"].get("message", "?")[:160])
            post_id = pdata.get("id", "")
        permalink = ""
        if post_id:
            async with httpx.AsyncClient(timeout=30) as client:
                meta = await _g(client, post_id, fields="permalink")
                permalink = meta.get("permalink", "")
        link = permalink or "https://instagram.com/reelbazaar.clips"
        clip["last_link"] = link
        clip_pipeline.mark_posted(clip.get("campaign", ""), clip.get("video_id", ""))
        errorbox.record_event("posted", "ig_poster", f"Reel post: {clip.get('title', '')[:60]}")
        import campaign_alarm

        campaign_alarm.posted_alarm(
            clip.get("campaign", ""), "instagram", link,
            title=clip.get("title", ""), join_url=clip.get("join_url", ""),
            quality_check_url=clip.get("ppsy_url") or clip.get("quality_check_url") or "",
        )
        return True
    except Exception as exc:
        errorbox.record_error("ig_poster", f"post fail: {type(exc).__name__}: {str(exc)[:140]}", heal="agli cycle me retry")
        return False

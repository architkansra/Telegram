import asyncio
import base64
import hashlib
import hmac
import json
import logging
import re
import os
import time
from datetime import datetime, timezone
from urllib.parse import quote

import httpx

import config
from approvals import Proposal

_bot_getter = None


def set_bot(getter) -> None:
    global _bot_getter
    _bot_getter = getter


def _bot():
    return _bot_getter() if _bot_getter else None


def _title(proposal: Proposal) -> str:
    topic = proposal.payload.get("topic", "")
    if topic:
        return topic
    body = proposal.body.lstrip("# ").splitlines()
    return body[0][:80] if body else proposal.title


def _missing(keys: list[str]) -> list[str]:
    values = {
        "TELEGRAM_BOT_TOKEN": config.TELEGRAM_BOT_TOKEN,
        "TELEGRAM_CHANNEL_ID": config.TELEGRAM_CHANNEL_ID,
        "DEVTO_API_KEY": config.DEVTO_API_KEY,
        "HASHNODE_API_KEY": config.HASHNODE_API_KEY,
        "PINTEREST_TOKEN": config.PINTEREST_TOKEN,
        "BLUESKY_HANDLE": config.BLUESKY_HANDLE,
        "BLUESKY_APP_PASSWORD": config.BLUESKY_APP_PASSWORD,
        "WORDPRESS_SITE_URL": config.WORDPRESS_SITE_URL,
        "WORDPRESS_ACCESS_TOKEN": config.WORDPRESS_ACCESS_TOKEN,
        "BUTTONDOWN_API_KEY": config.BUTTONDOWN_API_KEY,
        "AMAZON_PARTNER_TAG": config.AMAZON_PARTNER_TAG,
        "TUMBLR_CONSUMER_KEY": config.TUMBLR_CONSUMER_KEY,
        "TUMBLR_CONSUMER_SECRET": config.TUMBLR_CONSUMER_SECRET,
        "TUMBLR_OAUTH_TOKEN": config.TUMBLR_OAUTH_TOKEN,
        "TUMBLR_OAUTH_SECRET": config.TUMBLR_OAUTH_SECRET,
        "RAPIDAPI_KEY": config.RAPIDAPI_KEY,
        "RAPIDAPI_OWNER_ID": config.RAPIDAPI_OWNER_ID,
        "X_CLIENT_ID": config.X_CLIENT_ID,
        "X_CLIENT_SECRET": config.X_CLIENT_SECRET,
    }
    return [key for key in keys if not values.get(key)]


async def commit_draft(job: str, slug: str, content: str) -> str:
    token = config.GITHUB_TOKEN
    if not token:
        return ""
    date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    stamp = datetime.now(timezone.utc).strftime("%H%M%S")
    path = f"drafts/{job}/{date}-{stamp}-{slug}.md"
    encoded = base64.b64encode(content.encode()).decode()
    url = f"https://api.github.com/repos/{config.GITHUB_REPO}/contents/{path}"
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    body = {
        "message": f"draft archive: {job}",
        "content": encoded,
        "branch": config.GITHUB_BRANCH,
    }
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.put(url, headers=headers, json=body)
            if response.status_code == 422:
                sha_response = await client.get(f"{url}?ref={config.GITHUB_BRANCH}", headers=headers)
                if sha_response.status_code == 200:
                    body["sha"] = sha_response.json()["sha"]
                    response = await client.put(url, headers=headers, json=body)
            if response.status_code >= 300:
                import errorbox

                errorbox.record_error(
                    "archive",
                    f"draft commit fail {job}: HTTP {response.status_code}: {response.text[:120]}",
                    heal="draft card me safe hai - agli approval pe dobara archive hoga",
                )
                logging.warning("draft commit failed for %s: %s", job, response.text[:200])
                return ""
        return path
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "archive",
            f"draft commit fail {job}: {type(exc).__name__}: {str(exc)[:120]}",
            heal="draft card me safe hai - agli approval pe dobara archive hoga",
        )
        return ""


def _archived(message: str, path: str) -> str:
    if path:
        return f"{message}\nArchive: {path}"
    return message


_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
_MD_BOLD_RE = re.compile(r"(?<!\w)\*([^*\n]+)\*(?!\w)")


def _plain_text(text: str) -> str:
    text = _MD_LINK_RE.sub(r"\1: \2", text)
    return _MD_BOLD_RE.sub(r"\1", text)


def _html_text(text: str) -> str:
    text = _MD_LINK_RE.sub(r'<a href="\2">\1</a>', text)
    return _MD_BOLD_RE.sub(r"<strong>\1</strong>", text)


def _key_missing(job: str, keys: list[str]) -> str:
    listing = ", ".join(keys)
    return (
        f"{job} approved, par publish nahi hua: {listing} key(s) missing hai. "
        "Repo Settings > Secrets > Actions me add karo, agli approval pe live chalega."
    )


DEVTO_TAG_WHITELIST = {
    "ai": "ai", "artificialintelligence": "ai", "agents": "ai", "agent": "ai",
    "automation": "automation", "automate": "automation", "workflow": "automation",
    "productivity": "productivity", "tools": "productivity", "money": "career",
    "earning": "career", "income": "career", "freelancing": "career", "career": "career",
    "beginners": "beginners", "beginner": "beginners", "basics": "beginners",
    "tutorial": "tutorial", "guide": "tutorial", "howto": "tutorial",
    "python": "python", "javascript": "javascript", "webdev": "webdev",
    "programming": "programming", "coding": "programming", "code": "programming",
    "chatgpt": "ai", "llm": "ai", "gpt": "ai",
}


def _devto_tags(topic: str) -> list[str]:
    words = re.findall(r"[a-zA-Z]+", (topic or "").lower())
    tags = []
    for word in words:
        tag = DEVTO_TAG_WHITELIST.get(word)
        if tag and tag not in tags:
            tags.append(tag)
        if len(tags) == 4:
            break
    return tags or ["ai", "automation"]


def _devto_description(proposal: Proposal) -> str:
    text = proposal.payload.get("content", proposal.body)
    text = re.sub(r"[#*`_\[\]()>!\-]", " ", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text[:140]


async def exec_devto(proposal: Proposal) -> str:
    keys = _missing(["DEVTO_API_KEY"])
    if keys:
        await _archive(proposal)
        return _key_missing("dev.to", keys)
    url = "https://dev.to/api/articles"
    headers = {"api-key": config.DEVTO_API_KEY, "Content-Type": "application/json"}
    payload = {
        "article": {
            "title": _title(proposal),
            "body_markdown": proposal.payload.get("content", proposal.body),
            "description": _devto_description(proposal),
            "tags": _devto_tags(proposal.payload.get("topic", "")),
            "published": True,
        }
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        article_url = response.json().get("url", "dev.to")
    path = await _archive(proposal)
    return _archived(f"dev.to pe publish ho gaya: {article_url}", path)


async def exec_hashnode(proposal: Proposal) -> str:
    keys = _missing(["HASHNODE_API_KEY"])
    if keys:
        await _archive(proposal)
        return _key_missing("Hashnode", keys)
    endpoint = "https://gql.hashnode.com"
    headers = {"Authorization": config.HASHNODE_API_KEY, "Content-Type": "application/json"}
    tags = _devto_tags(proposal.payload.get("topic", ""))
    async with httpx.AsyncClient(timeout=60, follow_redirects=True) as client:
        pub_res = await client.post(
            endpoint,
            headers=headers,
            json={
                "query": "query pub($host: String!) { publication(host: $host) { id } }",
                "variables": {"host": config.HASHNODE_HOST},
            },
        )
        pub_res.raise_for_status()
        pub_data = pub_res.json()
        errors = pub_data.get("errors")
        if errors or not pub_data.get("data", {}).get("publication"):
            raise RuntimeError(f"Hashnode publication not found: {errors or pub_data}")
        publication_id = pub_data["data"]["publication"]["id"]
        content = proposal.payload.get("content", proposal.body)
        mutation = (
            "mutation createPost($input: CreatePostInput!) { createPost(input: $input) "
            "{ post { url } } }"
        )
        base_input = {
            "publicationId": publication_id,
            "title": _title(proposal),
            "content": {"markdown": content},
        }
        tagged = dict(base_input, tags=[{"slug": t, "name": t.replace("-", " ").title()} for t in tags])
        post_res = await client.post(
            endpoint, headers=headers, json={"query": mutation, "variables": {"input": tagged}}
        )
        post_data = post_res.json()
        if post_data.get("errors"):
            post_res = await client.post(
                endpoint, headers=headers, json={"query": mutation, "variables": {"input": base_input}}
            )
            post_data = post_res.json()
            if post_data.get("errors"):
                raise RuntimeError(f"Hashnode createPost failed: {post_data['errors']}")
        article_url = post_data.get("data", {}).get("createPost", {}).get("post", {}).get("url", "hashnode")
    path = await _archive(proposal)
    return _archived(f"Hashnode pe publish ho gaya: {article_url}", path)


def _pin_crypt(data: bytes, key: str) -> bytes:
    stream = b""
    counter = 0
    while len(stream) < len(data):
        stream += hashlib.sha256(f"{key}:{counter}".encode()).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(data, stream))


def _pin_token_cache() -> dict:
    enc_path = os.path.join(config.STATE_DIR, "pinterest_token.enc")
    if os.path.exists(enc_path) and config.PINTEREST_CRYPT_KEY:
        try:
            blob = base64.b64decode(open(enc_path).read())
            raw = _pin_crypt(blob, config.PINTEREST_CRYPT_KEY).decode()
            try:
                data = json.loads(raw)
            except ValueError:
                return {"rt": raw}
            if isinstance(data, dict):
                return data
            return {"rt": raw}
        except Exception:
            pass
    return {"rt": config.PINTEREST_REFRESH_TOKEN}


def _pin_save_cache(cache: dict) -> None:
    enc_path = os.path.join(config.STATE_DIR, "pinterest_token.enc")
    if not config.PINTEREST_CRYPT_KEY:
        import errorbox

        errorbox.record_error(
            "pinterest",
            "token cache save nahi hua - PINTEREST_CRYPT_KEY secret nahi hai - "
            "har run me refresh dobara hoga (kaam chalega, par limit jaldi aayegi)",
        )
        return
    blob = base64.b64encode(_pin_crypt(json.dumps(cache).encode(), config.PINTEREST_CRYPT_KEY)).decode()
    try:
        with open(enc_path, "w") as handle:
            handle.write(blob)
    except OSError as exc:
        import errorbox

        errorbox.record_error(
            "pinterest",
            f"token cache write fail: {type(exc).__name__}: {str(exc)[:100]} - "
            "is run me token memory me hai, agli run me refresh dobara hoga",
        )


async def _pin_access_token() -> tuple[str, str]:
    cache = _pin_token_cache()
    at = cache.get("at") or ""
    exp = float(cache.get("exp") or 0)
    if at and exp - time.time() > 3600:
        return at, "cached-token"
    rt = cache.get("rt") or config.PINTEREST_REFRESH_TOKEN
    if not rt:
        import errorbox

        errorbox.record_error(
            "pinterest",
            "refresh token missing - Pinterest auto-refresh nahi ho sakta",
            heal="PINTEREST_REFRESH_TOKEN secret ek baar update karo - uske baad token kabhi expire nahi hoga",
        )
        return config.PINTEREST_TOKEN, "no-refresh-token"
    basic = base64.b64encode(
        f"{config.PINTEREST_CLIENT_ID}:{config.PINTEREST_CLIENT_SECRET}".encode()
    ).decode()
    async with httpx.AsyncClient(timeout=60) as client:
        res = await client.post(
            "https://api.pinterest.com/v5/oauth/token",
            headers={"Authorization": f"Basic {basic}"},
            data={
                "grant_type": "refresh_token",
                "refresh_token": rt,
                "scope": "boards:read,boards:write,pins:read,pins:write",
            },
        )
    if res.status_code not in (200, 201):
        import errorbox

        errorbox.record_error(
            "pinterest",
            f"token refresh fail ({res.status_code}): {res.text[:150]} - "
            "naya authorize flow chalao ya PINTEREST_REFRESH_TOKEN update karo",
        )
        return config.PINTEREST_TOKEN, "refresh-fail-static"
    data = res.json()
    new_rt = data.get("refresh_token", "")
    new_at = data.get("access_token", "")
    expires_in = int(data.get("expires_in") or 0) or 25 * 86400
    cache.update({"rt": new_rt or rt, "at": new_at, "exp": time.time() + expires_in})
    _pin_save_cache(cache)
    try:
        import state_store

        state_store.set_key_expiry("PINTEREST_TOKEN", time.time() + expires_in)
    except Exception:
        pass
    return new_at or config.PINTEREST_TOKEN, "refreshed"


async def exec_pin(proposal: Proposal) -> str:
    keys = _missing(["PINTEREST_TOKEN"])
    if keys:
        await _archive(proposal)
        return _key_missing("Pinterest", keys)
    access_token, token_note = await _pin_access_token()
    headers = {"Authorization": f"Bearer {access_token}", "Content-Type": "application/json"}
    image_b64 = _render_design_png(_title(proposal))
    if not image_b64:
        raise RuntimeError("Pinterest pin image render fail")
    async with httpx.AsyncClient(timeout=120) as client:
        boards_res = await client.get("https://api.pinterest.com/v5/boards", headers=headers)
        boards_res.raise_for_status()
        boards = boards_res.json().get("items", [])
        if not boards:
            raise RuntimeError("Pinterest pe koi board nahi mila — ek board banao")
        wanted = (config.PINTEREST_BOARD_NAME or "").strip().lower()
        board = next((b for b in boards if str(b.get("name", "")).strip().lower() == wanted), boards[0])
        pin_payload = {
            "title": _title(proposal)[:100],
            "description": _devto_description(proposal)[:500],
            "board_id": board["id"],
            "media_source": {"source_type": "image_base64", "data": image_b64},
        }
        link = proposal.payload.get("link") or proposal.payload.get("product_url")
        if link:
            pin_payload["link"] = link
        pin_res = await client.post(
            "https://api.pinterest.com/v5/pins", headers=headers, json={"pin": pin_payload}
        )
        if pin_res.status_code not in (200, 201):
            raise RuntimeError(f"Pinterest pin fail ({pin_res.status_code}): {pin_res.text[:150]}")
        pin_url = f"https://pinterest.com/pin/{pin_res.json().get('id', '')}"
    path = await _archive(proposal)
    return _archived(f"Pinterest pe pin ho gaya ({board.get('name', 'board')}): {pin_url}", path)


async def exec_bluesky(proposal: Proposal) -> str:
    keys = _missing(["BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"])
    if keys:
        await _archive(proposal)
        return _key_missing("Bluesky", keys)
    text = _plain_text(proposal.payload.get("content", proposal.body))[:300]
    base = "https://bsky.social/xrpc"
    async with httpx.AsyncClient(timeout=60) as client:
        session = await client.post(
            f"{base}/com.atproto.server.createSession",
            json={"identifier": config.BLUESKY_HANDLE, "password": config.BLUESKY_APP_PASSWORD},
        )
        session.raise_for_status()
        access = session.json()["accessJwt"]
        did = session.json()["did"]
        record = {
            "repo": did,
            "collection": "app.bsky.feed.post",
            "record": {"text": text, "createdAt": datetime.now(timezone.utc).isoformat()},
        }
        response = await client.post(
            f"{base}/com.atproto.repo.createRecord",
            headers={"Authorization": f"Bearer {access}"},
            json=record,
        )
        response.raise_for_status()
        uri = response.json().get("uri", "")
        post_url = ""
        if uri:
            rkey = uri.rsplit("/", 1)[-1]
            handle = config.BLUESKY_HANDLE.lstrip("@")
            post_url = f"https://bsky.app/profile/{handle}/post/{rkey}"
    path = await _archive(proposal)
    if post_url:
        return _archived(f"Bluesky pe post LIVE: {post_url}", path)
    return _archived("Bluesky pe post ho gaya.", path)


async def exec_wordpress(proposal: Proposal) -> str:
    keys = _missing(["WORDPRESS_SITE_URL", "WORDPRESS_ACCESS_TOKEN"])
    if keys:
        await _archive(proposal)
        return _key_missing("WordPress", keys)
    site = config.WORDPRESS_SITE_URL.rstrip("/").replace("https://", "").replace("http://", "")
    payload = {
        "title": _title(proposal),
        "content": proposal.payload.get("content", proposal.body),
        "status": "publish",
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            f"https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts/new",
            headers={"Authorization": f"Bearer {config.WORDPRESS_ACCESS_TOKEN}"},
            data=payload,
        )
        response.raise_for_status()
        link = response.json().get("URL", f"https://{site}")
    path = await _archive(proposal)
    return _archived(f"WordPress pe publish ho gaya: {link}", path)


async def exec_buttondown(proposal: Proposal) -> str:
    keys = _missing(["BUTTONDOWN_API_KEY"])
    if keys:
        await _archive(proposal)
        return _key_missing("Buttondown", keys)
    payload = {
        "subject": _title(proposal),
        "body": _html_text(proposal.payload.get("content", proposal.body)),
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            "https://api.buttondown.email/v1/emails",
            headers={"Authorization": f"Token {config.BUTTONDOWN_API_KEY}"},
            json=payload,
        )
        response.raise_for_status()
    path = await _archive(proposal)
    return _archived("Newsletter draft Buttondown pe queue ho gaya (drafts me review karo).", path)


async def _send_channel(text: str) -> str:
    keys = _missing(["TELEGRAM_BOT_TOKEN", "TELEGRAM_CHANNEL_ID"])
    if keys:
        return _key_missing("Telegram channel", keys)
    bot = _bot()
    if bot is None:
        return "Bot session available nahi tha; draft archive me safe hai."
    channel = config.TELEGRAM_CHANNEL_ID
    if not channel.startswith("-"):
        channel = f"@{channel}" if not channel.isdigit() else channel
    variants = [channel]
    if channel.startswith("@"):
        alt = channel[1:]
        if alt not in variants:
            variants.append(alt)
    elif channel.lstrip("-").isdigit() and not channel.startswith("-100"):
        variants.append(f"-100{channel.lstrip('-')}")
    diag = ""
    text = _plain_text(text)
    for attempt, chat in enumerate(variants):
        try:
            sent = await bot.send_message(chat_id=chat, text=text[:4000])
        except Exception as exc:
            diag = f"{type(exc).__name__}: {exc}"
            import errorbox

            errorbox.record_event(
                "channel_send",
                f"attempt {attempt + 1}/{len(variants)} chat={chat}",
                diag[:180],
            )
            if "chat not found" in str(exc).lower() and attempt == 0:
                try:
                    info = await bot.get_chat(chat)
                    diag += f" | get_chat OK ({info.id}) par send fail"
                except Exception as gexc:
                    diag += f" | get_chat bhi fail: {type(gexc).__name__}"
            continue
        if not chat.startswith("-"):
            link = f"https://t.me/{chat.lstrip('@')}/{sent.message_id}"
            return f"Channel pe post LIVE: {link}"
        return f"Channel pe post ho gaya: {chat}"
    return (
        f"channel send fail ({diag[:200]}) - FIX: Telegram me channel kholo > "
        "channel name tap karo > Administrators > Add Admin > apna earning bot select karo > "
        "Post Messages ON karo. Sirf member banana kaafi nahi, ADMIN hona chahiye."
    )


async def exec_telegram_channel(proposal: Proposal) -> str:
    result = await _send_channel(proposal.payload.get("content", proposal.body))
    path = await _archive(proposal)
    return _archived(result, path)


async def exec_stars_channel(proposal: Proposal) -> str:
    text = (
        "⭐ Members-only content\n\n"
        + proposal.payload.get("content", proposal.body)
        + "\n\n(Channel settings me Stars monetization on hai.)"
    )
    result = await _send_channel(text)
    path = await _archive(proposal)
    return _archived(result, path)


async def exec_affiliate(proposal: Proposal) -> str:
    import errorbox

    keys = _missing(["AMAZON_PARTNER_TAG"])
    if keys:
        await _archive(proposal)
        return _key_missing("Amazon Associates", keys)
    content = proposal.payload.get("content", proposal.body)
    deal_links = re.findall(r"https?://(?:www\.)?amazon\.\S+", content)
    if deal_links:
        for link in deal_links[:5]:
            errorbox.record_event("affiliate", "amazon", link[:150])
    else:
        errorbox.record_event(
            "no_amazon_link", "affiliate_deals", "deal post me koi Amazon link nahi - earning zero rahegi"
        )
        errorbox.record_error(
            "affiliate_deals",
            "approved deal content me koi Amazon affiliate link nahi mila (tag missing?)",
            heal="draft generator prompt check karo - link me ?tag=AMAZON_PARTNER_TAG hona chahiye",
        )
    result = await _send_channel(content)
    link_note = f" {len(deal_links)} Amazon links tracked." if deal_links else " Content me koi Amazon link nahi mila."
    path = await _archive(proposal)
    return _archived(f"Deal channel pe post hui (tag: {config.AMAZON_PARTNER_TAG}).{link_note} {result}", path)


def _tumblr_auth_header(method: str, url: str, body_params: dict) -> str:
    oauth = {
        "oauth_consumer_key": config.TUMBLR_CONSUMER_KEY,
        "oauth_nonce": os.urandom(16).hex(),
        "oauth_signature_method": "HMAC-SHA1",
        "oauth_timestamp": str(int(time.time())),
        "oauth_token": config.TUMBLR_OAUTH_TOKEN,
        "oauth_version": "1.0",
    }
    all_params = {**oauth, **body_params}
    base_items = sorted((quote(k, safe=""), quote(v, safe="")) for k, v in all_params.items())
    base_str = "&".join(f"{k}={v}" for k, v in base_items)
    base = "&".join([method.upper(), quote(url, safe=""), quote(base_str, safe="")])
    key = f"{quote(config.TUMBLR_CONSUMER_SECRET, safe='')}&{quote(config.TUMBLR_OAUTH_SECRET, safe='')}"
    digest = hmac.new(key.encode(), base.encode(), hashlib.sha1).digest()
    oauth["oauth_signature"] = base64.b64encode(digest).decode()
    return "OAuth " + ", ".join(f'{quote(k, safe="")}="{quote(v, safe="")}"' for k, v in sorted(oauth.items()))


async def exec_tumblr(proposal: Proposal) -> str:
    keys = _missing(
        ["TUMBLR_CONSUMER_KEY", "TUMBLR_CONSUMER_SECRET", "TUMBLR_OAUTH_TOKEN", "TUMBLR_OAUTH_SECRET"]
    )
    if keys:
        await _archive(proposal)
        return _key_missing("Tumblr", keys)
    blog = getattr(config, "TUMBLR_BLOG", "saanchitagents")
    url = f"https://api.tumblr.com/v2/blog/{blog}/post"
    body = {
        "type": "text",
        "title": _title(proposal)[:120],
        "body": proposal.payload.get("content", proposal.body),
    }
    headers = {
        "Authorization": _tumblr_auth_header("POST", url, body),
        "Content-Type": "application/x-www-form-urlencoded",
    }
    encoded = "&".join(f"{quote(k, safe='')}={quote(v, safe='')}" for k, v in body.items())
    path = await _archive(proposal)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, content=encoded, headers=headers)
    if resp.status_code in (200, 201):
        post_id = resp.json().get("response", {}).get("id")
        post_url = f"https://{blog}.tumblr.com/post/{post_id}" if post_id else ""
        if post_url:
            return f"Tumblr pe LIVE publish ho gaya: {post_url} Draft backup: {path}"
        return f"Tumblr pe LIVE publish ho gaya (blog: {blog}, post id: {post_id}). Draft backup: {path}"
    return f"Tumblr post fail hua ({resp.status_code}): {resp.text[:200]} Draft safe: {path}"


PUBLISH_GUIDES = {
    "itchio": (
        "1) itch.io/dashboard pe jao -> Upload new project\n"
        "2) Title + description copy-paste karo (bot ne likha hai)\n"
        "3) PDF/ZIP attach karo (draft repo me hai)\n"
        "4) Price $4.99 -> Visibility: Public -> Save\n"
        "Payout: PayPal/Payoneer (Settings -> App payments)"
    ),
}

APIFY_ACTOR_NAME = "saanchit-agents-auto"

APIFY_ACTOR_FILES = [
    {
        "name": "Dockerfile",
        "format": "TEXT",
        "content": (
            "FROM apify/actor-python:3.13\n"
            "RUN pip install -r requirements.txt\n"
            "COPY . ./\n"
            "CMD python3 main.py\n"
        ),
    },
    {
        "name": "requirements.txt",
        "format": "TEXT",
        "content": "apify\n",
    },
    {
        "name": "main.py",
        "format": "TEXT",
        "content": (
            "import asyncio\n"
            "from apify import Actor\n"
            "\n"
            "async def main():\n"
            "    async with Actor:\n"
            "        Actor.log.info('Saanchit Agents auto actor running')\n"
            "        await Actor.push_data({'status': 'hello-from-agents'})\n"
            "\n"
            "if __name__ == '__main__':\n"
            "    asyncio.run(main())\n"
        ),
    },
]

MANUAL_CLICK_JOBS = {"itchio"}


def _manual_click_note(job: str) -> str:
    if job not in MANUAL_CLICK_JOBS:
        return ""
    return (
        "[1-CLICK MANUAL] Bot ne sab kuch bana diya hai. "
        "Tumhe sirf ye final click karna hai:\n"
        + PUBLISH_GUIDES.get(job, "")
    )


async def exec_apify(proposal: Proposal) -> str:
    import errorbox

    keys = _missing(["APIFY_TOKEN"])
    if keys:
        await _archive(proposal)
        return _key_missing("Apify", keys)
    path = await _archive(proposal)
    headers = {"Authorization": f"Bearer {config.APIFY_TOKEN}"}
    async with httpx.AsyncClient(timeout=60) as client:
        resp = await client.post(
            "https://api.apify.com/v2/acts",
            headers=headers,
            json={"name": APIFY_ACTOR_NAME, "title": "Saanchit Agents Auto Actor"},
        )
        if resp.status_code == 409:
            lst = await client.get("https://api.apify.com/v2/acts", headers=headers, params={"my": "true", "limit": 100})
            actors = lst.json().get("data", {}).get("items", []) if lst.status_code == 200 else []
            actor = next((a for a in actors if a.get("name") == APIFY_ACTOR_NAME), None)
            if not actor:
                errorbox.record_error("apify", f"actor lookup fail HTTP {lst.status_code}")
                return _archived(f"Apify actor pehle se hai par lookup fail ({lst.status_code}). Draft safe: {path}", path)
        elif resp.status_code not in (200, 201):
            errorbox.record_error("apify", f"actor create fail {resp.status_code}: {resp.text[:150]}")
            return _archived(f"Apify actor create fail ({resp.status_code}): {resp.text[:150]} Draft safe: {path}", path)
        else:
            actor = resp.json().get("data")
        actor_id = actor.get("id")
        ver = await client.put(
            f"https://api.apify.com/v2/acts/{actor_id}/versions/0.1",
            headers=headers,
            json={
                "versionNumber": "0.1",
                "buildTag": "latest",
                "sourceType": "SOURCE_FILES",
                "sourceFiles": APIFY_ACTOR_FILES,
            },
        )
        if ver.status_code not in (200, 201):
            errorbox.record_error("apify", f"version upload fail {ver.status_code}: {ver.text[:150]}")
            return _archived(f"Apify version upload fail ({ver.status_code}): {ver.text[:150]} Draft safe: {path}", path)
        build = await client.post(
            f"https://api.apify.com/v2/acts/{actor_id}/builds",
            headers=headers,
            params={"version": "0.1"},
        )
    if build.status_code in (200, 201):
        errorbox.record_event("apify_actor", "apify", f"actor deployed: https://console.apify.com/actors/{actor_id}")
        return _archived(
            f"Apify actor ZERO-CLICK deploy ho gaya! Build chalu hai. "
            f"Console: https://console.apify.com/actors/{actor_id} "
            f"(har run pe usage income — payout: Settings -> Billing -> PayPal)",
            path,
        )
    errorbox.record_error("apify", f"build trigger fail {build.status_code}: {build.text[:150]}")
    return _archived(f"Apify build trigger fail ({build.status_code}): {build.text[:150]} Actor+code upload ho gaya tha, manual build karlo. Draft safe: {path}", path)


def _rapidapi_dataset(proposal: Proposal) -> dict:
    topic = _title(proposal)
    body = proposal.payload.get("content", proposal.body)
    items = [line.strip().lstrip("#*- ").strip() for line in body.splitlines()]
    items = [i for i in items if len(i) > 25][:10]
    return {
        "topic": topic,
        "provider": "Saanchit Agents",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(items),
        "items": items or [topic],
    }


def _rapidapi_spec(topic: str, slug: str) -> dict:
    base = _pages_url().rstrip("/")
    return {
        "openapi": "3.0.0",
        "info": {
            "title": f"{topic[:60]} by Saanchit Agents",
            "description": f"Daily-updated {topic.lower()} data, auto-published by the Saanchit Agents automation. Free tier available.",
            "version": datetime.now(timezone.utc).strftime("1.0.%Y%m%d"),
            "x-category": "Data",
        },
        "servers": [{"url": base}],
        "paths": {
            f"/api/{slug}.json": {
                "get": {
                    "summary": f"Get {topic[:60]} data",
                    "operationId": f"get{slug.replace('-', ' ').title().replace(' ', '')}",
                    "responses": {
                        "200": {
                            "description": "JSON dataset",
                            "content": {"application/json": {"schema": {"type": "object"}}},
                        }
                    },
                }
            }
        },
    }


async def exec_rapidapi(proposal: Proposal) -> str:
    missing = _missing(["RAPIDAPI_KEY", "RAPIDAPI_OWNER_ID"])
    if missing:
        await _archive(proposal)
        return _key_missing("RapidAPI", missing)
    if not config.GITHUB_TOKEN:
        await _archive(proposal)
        return _key_missing("RapidAPI", ["GITHUB_TOKEN"])
    path = await _archive(proposal)
    topic = _title(proposal)
    slug = proposal.payload.get("slug", "dataset")
    dataset = _rapidapi_dataset(proposal)
    spec = _rapidapi_spec(topic, slug)
    if not await commit_site_file(f"api/{slug}.json", json.dumps(dataset, ensure_ascii=False, indent=2)):
        return _archived(f"RapidAPI data file Pages pe commit nahi hui (GITHUB_TOKEN?). Draft safe: {path}", path)
    files = {
        "ownerId": (None, config.RAPIDAPI_OWNER_ID),
        "file": ("openapi.json", json.dumps(spec), "application/json"),
    }
    from urllib.parse import urlparse

    host = os.getenv("RAPIDAPI_HOST") or urlparse(config.RAPIDAPI_PLATFORM_URL).netloc
    headers = {"x-rapidapi-key": config.RAPIDAPI_KEY, "x-rapidapi-host": host}
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(config.RAPIDAPI_PLATFORM_URL, headers=headers, files=files)
    if response.status_code not in (200, 201):
        hint = (
            " Ye Platform API key nahi hai - Provider Dashboard > Platform API se "
            "nayi key lo aur RAPIDAPI_KEY update karo."
            if response.status_code == 404
            else ""
        )
        return _archived(
            f"RapidAPI listing upload fail ({response.status_code}): {response.text[:300]}{hint} "
            f"Data live hai: {_pages_url()}api/{slug}.json Draft safe: {path}",
            path,
        )
    await _verify_pages_url(f"{_pages_url()}api/{slug}.json", "rapidapi")
    data = response.json() if response.headers.get("content-type", "").startswith("application/json") else {}
    api_id = data.get("id") or data.get("api_id") or ""
    hub_link = f"https://rapidapi.com/{api_id}" if api_id else "https://rapidapi.com/developer/dashboard"
    return _archived(
        f"RapidAPI listing ZERO-CLICK upload ho gayi! Backend live: {_pages_url()}api/{slug}.json "
        f"Dashboard: {hub_link} (pricing + publish wahan se verify hota hai, "
        f"payout: PayPal-only). Draft backup: {path}",
        path,
    )


async def exec_mini_app(proposal: Proposal) -> str:
    path = await _archive(proposal)
    if not config.GITHUB_TOKEN:
        return _key_missing("Mini App", ["GITHUB_TOKEN"])
    from telegram import MenuButtonWebApp, WebAppInfo

    site_ok = await commit_site_file("site/index.html", _storefront_html())
    if not site_ok:
        return _archived(
            "Mini App site commit fail (GITHUB_TOKEN?). Draft safe: " + path,
            path,
        )
    pages_url = _pages_url()
    headers = {"Authorization": f"Bearer {config.GITHUB_TOKEN}", "Accept": "application/vnd.github+json"}
    async with httpx.AsyncClient(timeout=60) as client:
        enable = await client.post(
            f"https://api.github.com/repos/{config.GITHUB_REPO}/pages",
            headers=headers,
            json={"source": {"branch": config.GITHUB_BRANCH, "path": "/"}},
        )
    pages_ready = enable.status_code in (201, 204, 409)
    if not pages_ready:
        return _archived(
            f"Mini App site bana diya ({pages_url}) par Pages enable nahi hua ({enable.status_code}). "
            "Repo Settings -> Pages -> branch select karo (1 click), phir menu button khud lag jayega. "
            "Draft safe: " + path,
            path,
        )
    await _verify_pages_url(pages_url, "mini_app")
    bot = _bot()
    if bot is None:
        return _archived(f"Mini App site live: {pages_url} (menu button agli run pe attach hoga). Draft safe: {path}", path)
    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="Open App", web_app=WebAppInfo(url=pages_url))
    )
    return _archived(
        f"Mini App ZERO-CLICK LIVE! Site: {pages_url} + menu button attach ho gaya. Draft backup: {path}",
        path,
    )


async def exec_draft(proposal: Proposal) -> str:
    path = await _archive(proposal)
    note = _manual_click_note(proposal.job)
    if path:
        message = "Approved draft repo me save ho gaya."
        if note:
            message = f"{message}\n\n{note}"
        else:
            message = f"{message} Keys add hone pe ye work live publish karega."
        return _archived(message, path)
    return "Approved, par GITHUB_TOKEN missing hai — draft repo me save nahi hua."


async def _archive(proposal: Proposal) -> str:
    slug = proposal.payload.get("slug", "post")
    return await commit_draft(
        proposal.job, slug, proposal.payload.get("content", proposal.body)
    )


def _md_to_nodes(content: str) -> list:
    nodes = []
    for block in content.splitlines():
        line = block.strip().lstrip("#*- ").strip()
        if not line:
            continue
        nodes.append({"tag": "p", "children": [line]})
    return nodes or [{"tag": "p", "children": [content[:200]]}]


async def exec_telegraph(proposal: Proposal) -> str:
    token_path = os.path.join(config.STATE_DIR, "telegraph_token.json")
    token = None
    if os.path.exists(token_path):
        with open(token_path, "r", encoding="utf-8") as handle:
            token = json.load(handle).get("access_token")
    async with httpx.AsyncClient(timeout=60) as client:
        if not token:
            response = await client.post(
                "https://api.telegra.ph/createAccount",
                json={"short_name": "AgentPress", "author_name": "Agent Team"},
            )
            response.raise_for_status()
            data = response.json()
            if not data.get("ok"):
                return f"Telegraph account create nahi hua: {data.get('error', 'unknown')}"
            token = data["result"]["access_token"]
            os.makedirs(config.STATE_DIR, exist_ok=True)
            with open(token_path, "w", encoding="utf-8") as handle:
                json.dump({"access_token": token}, handle)
        payload = {
            "access_token": token,
            "title": _title(proposal),
            "content": _md_to_nodes(proposal.payload.get("content", proposal.body)),
            "return_content": False,
        }
        page_data = None
        for attempt in range(4):
            page = await client.post("https://api.telegra.ph/createPage", json=payload)
            page.raise_for_status()
            page_data = page.json()
            if page_data.get("ok"):
                break
            if page_data.get("error") != "ACCOUNT_NOT_FOUND":
                return f"Telegraph publish fail: {page_data.get('error', 'unknown')}"
            await asyncio.sleep(3 * (attempt + 1))
        if page_data is None or not page_data.get("ok"):
            return "Telegraph publish fail: account abhi sync nahi hua, dobara approval do."
        page_url = page_data["result"]["url"]
    path = await _archive(proposal)
    return _archived(f"Telegraph pe live publish ho gaya: {page_url}", path)


def _load_bold_font(size: int):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    try:
        import matplotlib

        candidates.append(
            os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf", "DejaVuSans-Bold.ttf")
        )
    except Exception:
        pass
    from PIL import ImageFont

    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def _render_design_png(quote: str):
    try:
        import io
        import textwrap

        from PIL import Image, ImageDraw
    except Exception:
        return None
    w, h = 2000, 2400
    img = Image.new("RGB", (w, h), (250, 248, 243))
    d = ImageDraw.Draw(img)
    font = _load_bold_font(150)
    lines = textwrap.wrap(quote, width=16)[:6]
    if not lines:
        lines = ["Saanchit Agents"]
    bbox = d.textbbox((0, 0), "Ag", font=font)
    line_h = (bbox[3] - bbox[1]) + 60
    y = (h - line_h * len(lines)) // 2
    for line in lines:
        lb = d.textbbox((0, 0), line, font=font)
        x = (w - (lb[2] - lb[0])) // 2
        d.text((x, y), line, font=font, fill=(35, 30, 60))
        y += line_h
    d.ellipse([w // 2 - 60, h - 260, w // 2 + 60, h - 140], fill=(0, 230, 190))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


async def commit_site_file(path: str, content: str) -> bool:
    token = config.GITHUB_TOKEN
    if not token:
        return False
    encoded = base64.b64encode(content.encode()).decode()
    url = f"https://api.github.com/repos/{config.GITHUB_REPO}/contents/{path}"
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    body = {"message": f"site update: {path}", "content": encoded, "branch": config.GITHUB_BRANCH}
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.put(url, headers=headers, json=body)
        if response.status_code == 422:
            sha = await client.get(f"{url}?ref={config.GITHUB_BRANCH}", headers=headers)
            if sha.status_code == 200:
                body["sha"] = sha.json()["sha"]
                response = await client.put(url, headers=headers, json=body)
        if response.status_code >= 300:
            import errorbox

            errorbox.record_error("pages", f"commit fail {path}: HTTP {response.status_code}")
        return response.status_code < 300
    return False


def _pages_url() -> str:
    owner, name = config.GITHUB_REPO.split("/", 1)
    return f"https://{owner}.github.io/{name}/"


async def _verify_pages_url(url: str, work: str) -> None:
    import errorbox

    try:
        async with httpx.AsyncClient(timeout=20, follow_redirects=True) as client:
            response = await client.get(url, headers={"User-Agent": "Mozilla/5.0"})
        if response.status_code >= 400:
            errorbox.record_event(
                "pages_url_404",
                work,
                f"{url} HTTP {response.status_code} - Pages build abhi chal raha hoga, agli run me re-check",
            )
            errorbox.record_error(
                work,
                f"Pages URL abhi live nahi ({url} HTTP {response.status_code})",
                heal="2-3 min baad khud build ho jata hai - agle run pe kaam theek ho to ignore",
            )
        else:
            errorbox.record_event("pages_url_ok", work, f"{url} live (HTTP {response.status_code})")
    except Exception as exc:
        errorbox.record_event("pages_url_404", work, f"{url} check fail: {type(exc).__name__}")


def _storefront_html() -> str:
    return """<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Saanchit Agents Store</title>
<style>
body{font-family:sans-serif;background:#1a0f3c;color:#fff;margin:0;text-align:center;padding:40px}
h1{color:#00e6be}p{color:#cfc6ff}
.card{background:#2c1a66;border-radius:16px;padding:24px;max-width:420px;margin:20px auto}
a{color:#00e6be}
</style></head><body>
<h1>Saanchit Agents</h1>
<p>AI agents wala automated earning system</p>
<div class="card"><h3>Merch</h3><p>T-shirts &amp; designs (Printify)</p><a href="https://saanchitkannsra.printify.me" target="_blank">Visit store</a></div>
<div class="card"><h3>Ebooks</h3><p>Guides &amp; prompt packs (Gumroad)</p><a href="https://gumroad.com" target="_blank">Coming up</a></div>
<div class="card"><h3>Newsletter</h3><p>Weekly AI earning digest</p><a href="https://buttondown.email/saanchit" target="_blank">Subscribe</a></div>
<p>24/7 automated - just approve</p>
</body></html>"""


async def exec_printify(proposal: Proposal) -> str:
    if not config.PRINTIFY_TOKEN:
        await _archive(proposal)
        return _key_missing("Printify", ["PRINTIFY_TOKEN"])
    headers = {"Authorization": f"Bearer {config.PRINTIFY_TOKEN}"}
    path = await _archive(proposal)
    quote = _title(proposal)
    async with httpx.AsyncClient(timeout=120) as client:
        shops = await client.get("https://api.printify.com/v1/shops.json", headers=headers)
        if shops.status_code != 200:
            return _archived(f"Printify shops fetch fail ({shops.status_code}). Draft safe: {path}", path)
        shop_list = shops.json()
        if not shop_list:
            return _archived(f"Printify token sahi hai par koi shop nahi mila — Pop-Up Store on karo. Draft safe: {path}", path)
        shop = shop_list[0]
        shop_id = config.PRINTIFY_SHOP_ID or str(shop["id"])

        image_b64 = _render_design_png(quote)
        image_id = ""
        if image_b64:
            up = await client.post(
                "https://api.printify.com/v1/uploads/images.json",
                headers=headers,
                json={
                    "file_name": f"design-{quote[:20].strip().replace(' ', '-') or 'agents'}.png",
                    "contents": f"data:image/png;base64,{image_b64}",
                },
            )
            if up.status_code in (200, 201):
                image_id = up.json().get("id", "")

        blueprints = await client.get("https://api.printify.com/v1/catalog/blueprints.json", headers=headers)
        blueprint_id = ""
        if blueprints.status_code == 200:
            bp_list = blueprints.json()
            tee = next((b for b in bp_list if "tee" in str(b.get("title", "")).lower()), None)
            chosen = tee or (bp_list[0] if bp_list else None)
            blueprint_id = str(chosen["id"]) if chosen else ""
        if not blueprint_id:
            return _archived(f"Printify blueprint catalog fetch fail. Draft safe: {path}", path)

        providers = await client.get(
            f"https://api.printify.com/v1/catalog/blueprints/{blueprint_id}/print_providers.json", headers=headers
        )
        if providers.status_code != 200 or not providers.json():
            return _archived(f"Printify print-provider fetch fail. Draft safe: {path}", path)
        provider_id = str(providers.json()[0]["id"])

        variants = await client.get(
            f"https://api.printify.com/v1/catalog/blueprints/{blueprint_id}/{provider_id}/variants.json",
            headers=headers,
        )
        if variants.status_code != 200 or not variants.json():
            return _archived(f"Printify variants fetch fail. Draft safe: {path}", path)
        variant_list = variants.json()[:3]
        variant_ids = [str(v["id"]) for v in variant_list]

        payload = {
            "title": quote[:80],
            "description": f"{quote} — automated by Saanchit Agents.",
            "blueprint_id": int(blueprint_id),
            "print_provider_id": int(provider_id),
            "variants": [{"id": int(vid), "price": 1499, "is_enabled": True} for vid in variant_ids],
        }
        if image_id:
            payload["print_areas"] = [
                {
                    "variant_ids": [int(vid) for vid in variant_ids],
                    "placeholders": [
                        {
                            "position": "front",
                            "images": [{"id": image_id, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}],
                        }
                    ],
                }
            ]
        create = await client.post(
            f"https://api.printify.com/v1/shops/{shop_id}/products.json", headers=headers, json=payload
        )
        if create.status_code not in (200, 201):
            return _archived(
                f"Printify product create fail ({create.status_code}): {create.text[:200]} Draft safe: {path}", path
            )
        product = create.json()
        product_id = product.get("id", "")
        pub = await client.post(
            f"https://api.printify.com/v1/shops/{shop_id}/products/{product_id}/publish.json",
            headers=headers,
            json={"title": True, "description": True, "images": True, "variants": True, "tags": True},
        )
        status = "LIVE publish ho gaya!" if pub.status_code in (200, 201) else "ban gaya (publish pending)."
        design_note = "bot-generated design ke saath" if image_id else "design ke bina (image render fail hua tha)"
        return _archived(
            f"Printify product {status} {design_note} "
            f"(shop: {shop.get('title')}, $14.99). "
            f"Console: https://printify.com/app/products/{product_id} Draft backup: {path}",
            path,
        )


async def exec_gumroad(proposal: Proposal) -> str:
    if not config.GUMROAD_ACCESS_TOKEN:
        await _archive(proposal)
        return _key_missing("Gumroad", ["GUMROAD_ACCESS_TOKEN"])
    path = await _archive(proposal)
    token = config.GUMROAD_ACCESS_TOKEN
    async with httpx.AsyncClient(timeout=60) as client:
        sales_resp = await client.get(
            "https://api.gumroad.com/v2/sales",
            params={"access_token": token},
        )
        sales = sales_resp.json().get("sales", []) if sales_resp.status_code == 200 else []
        total = sum(float(s.get("price", 0)) for s in sales) / 100
        products_res = await client.get(
            "https://api.gumroad.com/v2/products",
            params={"access_token": token},
        )
        products = products_res.json().get("products", []) if products_res.status_code == 200 else []
        drafts = [p for p in products if not p.get("published")]
        if drafts:
            stuck = drafts[0]
            enable = await client.put(
                f"https://api.gumroad.com/v2/products/{stuck.get('id')}/enable",
                params={"access_token": token},
            )
            if enable.status_code in (200, 201):
                return _archived(
                    f"Gumroad purana draft product LIVE kar diya (duplicate nahi banaya): "
                    f"{stuck.get('short_url') or stuck.get('name')} "
                    f"({len(drafts) - 1} aur draft bache). Sales ab tak: {len(sales)}, ${total:.2f}. "
                    f"Draft backup: {path}",
                    path,
                )
            return _archived(
                f"Gumroad draft enable fail ({enable.status_code}): {enable.text[:200]} "
                f"{len(drafts)} draft pade hain - payout/email confirm karo. Draft safe: {path}",
                path,
            )
        create = await client.post(
            "https://api.gumroad.com/v2/products",
            params={"access_token": token},
            data={
                "name": _title(proposal)[:80],
                "price": "499",
                "description": proposal.payload.get("content", proposal.body)[:5000],
            },
        )
        if create.status_code not in (200, 201):
            return _archived(
                f"Gumroad product create fail ({create.status_code}): {create.text[:200]} "
                f"Sales ab tak: {len(sales)}, ${total:.2f}. Draft safe: {path}",
                path,
            )
        data = create.json().get("data") or create.json()
        product = data.get("product", data) if isinstance(data, dict) else {}
        product_id = product.get("id", "")
        if product_id:
            try:
                body = proposal.payload.get("content", proposal.body)
                presign = await client.post(
                    "https://api.gumroad.com/v2/uploads/presign",
                    params={"access_token": token},
                    data={"name": f"{product.get('permalink', 'ebook') or 'ebook'}.txt", "file_size": str(len(body.encode()))},
                )
                if presign.status_code in (200, 201):
                    upload = presign.json().get("data") or presign.json()
                    upload_url = upload.get("presigned_url") or upload.get("url") or ""
                    upload_id = upload.get("id", "")
                    if upload_url and upload_id:
                        await client.put(upload_url, content=body.encode(), headers={"Content-Type": "text/plain"})
                        await client.post(
                            f"https://api.gumroad.com/v2/uploads/{upload_id}/complete",
                            params={"access_token": token},
                        )
                        await client.put(
                            f"https://api.gumroad.com/v2/products/{product_id}",
                            params={"access_token": token},
                            data={"files[]": upload_id},
                        )
            except Exception as exc:
                logging.warning("gumroad file attach skipped: %s", exc)
                try:
                    import errorbox

                    errorbox.record_error(
                        "gumroad",
                        f"product FILE ATTACH fail - bina design file ke product live ho sakta hai: {type(exc).__name__}: {str(exc)[:120]}",
                        heal="gumroad dashboard me file manually attach karo",
                    )
                except Exception:
                    pass
    published = product.get("published")
    warning = data.get("warning") or product.get("warning")
    url = product.get("short_url") or product.get("preview_url") or ""
    sales_note = f"Sales ab tak: {len(sales)}, ${total:.2f}. "
    if published:
        return _archived(
            f"Gumroad product ZERO-CLICK LIVE ho gaya! \U0001f389 {url} {sales_note}Draft backup: {path}",
            path,
        )
    note = f" Warning: {str(warning)[:350]}" if warning else ""
    return _archived(
        f"Gumroad product ban gaya (draft me hai){note}. "
        f"Payout method connect karke PUT /products/:id/enable ya dashboard se publish karo. "
        f"{sales_note}Draft backup: {path}",
        path,
    )


def _split_tweets(content: str, limit: int = 5) -> list:
    import re as re_mod

    text = re_mod.sub(r"[*_`#>]", "", content or "").strip()
    if not text:
        return []
    parts = [p.strip() for p in text.split("---") if p.strip()] if "---" in text else [text]
    tweets: list = []
    for part in parts:
        while part and len(tweets) < limit:
            if len(part) <= 270:
                tweets.append(part)
                part = ""
            else:
                cut = part.rfind(" ", 0, 270)
                cut = cut if cut > 80 else 270
                tweets.append(part[:cut].strip())
                part = part[cut:].strip()
        if len(tweets) >= limit:
            break
    if tweets and "t.me/saanchitagents" not in tweets[-1]:
        cta = "\U0001f916 AI automation system: https://t.me/saanchitagents"
        if len(tweets[-1]) + len(cta) + 2 <= 280:
            tweets[-1] = f"{tweets[-1]}\n\n{cta}"
        else:
            tweets.append(cta)
    return tweets


X_TOKEN_FILE = "state/x_oauth.json.enc"


def _x_box() -> any:
    import hashlib
    from nacl.secret import SecretBox

    return SecretBox(hashlib.sha256(config.X_CLIENT_SECRET.encode()).digest())


def _x_decrypt(blob: str):
    import json

    return json.loads(_x_box().decrypt(base64.b64decode(blob)).decode())


def _x_encrypt(data: dict) -> str:
    import json
    from nacl.utils import random as random_bytes

    box = _x_box()
    encrypted = box.encrypt(json.dumps(data).encode(), random_bytes(box.NONCE_SIZE))
    return base64.b64encode(encrypted).decode()


async def _x_commit_token(token_data: dict) -> None:
    if not await commit_site_file(X_TOKEN_FILE, _x_encrypt(token_data)):
        logging.warning("X token file commit fail; refresh token rotate risk")


async def _x_access_token(client: httpx.AsyncClient):
    import os
    import time

    token_data = None
    if os.path.exists(os.path.join(config.STATE_DIR, "x_oauth.json.enc")):
        try:
            with open(os.path.join(config.STATE_DIR, "x_oauth.json.enc"), encoding="utf-8") as handle:
                token_data = _x_decrypt(handle.read().strip())
        except Exception:
            token_data = None
    if token_data and token_data.get("expires_at", 0) > time.time() + 120:
        return token_data, None
    refresh_token = (token_data or {}).get("refresh_token") or config.X_REFRESH_TOKEN
    if not refresh_token:
        return None, "no refresh token"
    try:
        response = await client.post(
            "https://api.twitter.com/2/oauth2/token",
            auth=(config.X_CLIENT_ID, config.X_CLIENT_SECRET),
            data={
                "grant_type": "refresh_token",
                "refresh_token": refresh_token,
                "client_id": config.X_CLIENT_ID,
            },
        )
    except Exception as exc:
        return None, f"refresh request error: {type(exc).__name__}: {exc}"
    if response.status_code != 200:
        return None, f"refresh fail ({response.status_code}): {response.text[:200]}"
    payload = response.json()
    token_data = {
        "access_token": payload["access_token"],
        "refresh_token": payload["refresh_token"],
        "expires_at": int(time.time()) + int(payload.get("expires_in", 7200)),
    }
    await _x_commit_token(token_data)
    return token_data, None


async def exec_x(proposal: Proposal) -> str:
    keys = _missing(["X_CLIENT_ID", "X_CLIENT_SECRET"])
    if keys:
        await _archive(proposal)
        return _key_missing("X (Twitter)", keys)
    tweets = _split_tweets(_plain_text(proposal.payload.get("content", proposal.body)))
    if not tweets:
        path = await _archive(proposal)
        return _archived("X: khali draft, kuch post nahi hua.", path)
    url = "https://api.twitter.com/2/tweets"
    posted_ids = proposal.payload.setdefault("_x_posted_ids", [])
    remaining = tweets[len(posted_ids):]
    reply_to = posted_ids[-1] if posted_ids else None
    last_id = None
    async with httpx.AsyncClient(timeout=60) as client:
        token_data, error = await _x_access_token(client)
        if error or not token_data:
            path = await _archive(proposal)
            return _archived(f"X token nahi mila: {error}. X_REFRESH_TOKEN secret check karo. Draft safe: {path}", path)
        for tweet in remaining:
            body = {"text": tweet}
            if reply_to:
                body["reply"] = {"in_reply_to_tweet_id": reply_to}
            response = await client.post(
                url,
                headers={
                    "Authorization": f"Bearer {token_data['access_token']}",
                    "Content-Type": "application/json",
                },
                json=body,
            )
            if response.status_code == 401:
                token_data, error = await _x_access_token(client)
                if error or not token_data:
                    path = await _archive(proposal)
                    return _archived(f"X token refresh fail: {error}. Draft safe: {path}", path)
                response = await client.post(
                    url,
                    headers={
                        "Authorization": f"Bearer {token_data['access_token']}",
                        "Content-Type": "application/json",
                    },
                    json=body,
                )
            if response.status_code not in (200, 201):
                path = await _archive(proposal)
                detail = response.text[:200]
                partial = ""
                if posted_ids:
                    partial = (
                        f" PARTIAL thread LIVE ({len(posted_ids)}/{len(tweets)} tweets): "
                        f"https://x.com/i/web/status/{posted_ids[-1]} - retry me aage ke tweets resume honge, purane dobara post NAHI honge."
                    )
                return _archived(f"X API fail ({response.status_code}): {detail}.{partial} Draft safe: {path}", path)
            last_id = response.json().get("data", {}).get("id")
            posted_ids.append(last_id)
            reply_to = last_id
    link = f"https://x.com/i/web/status/{last_id}" if last_id else "https://x.com"
    path = await _archive(proposal)
    return _archived(f"X pe {len(tweets)}-tweet thread LIVE ho gaya: {link}", path)


EXECUTORS = {
    "telegraph": exec_telegraph,
    "printify": exec_printify,
    "gumroad": exec_gumroad,
    "devto": exec_devto,
    "hashnode": exec_hashnode,
    "pinterest": exec_pin,
    "bluesky": exec_bluesky,
    "x": exec_x,
    "wordpress": exec_wordpress,
    "buttondown": exec_buttondown,
    "telegram_channel": exec_telegram_channel,
    "stars_paid_media": exec_stars_channel,
    "star_subscriptions": exec_stars_channel,
    "affiliate_deals": exec_affiliate,
    "tumblr": exec_tumblr,
    "mini_app": exec_mini_app,
    "apify": exec_apify,
    "rapidapi": exec_rapidapi,
}
DRAFT_EXECUTOR = exec_draft

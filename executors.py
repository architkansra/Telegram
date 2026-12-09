import asyncio
import base64
import hashlib
import hmac
import json
import logging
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
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.put(url, headers=headers, json=body)
        if response.status_code == 422:
            sha_response = await client.get(f"{url}?ref={config.GITHUB_BRANCH}", headers=headers)
            if sha_response.status_code == 200:
                body["sha"] = sha_response.json()["sha"]
                response = await client.put(url, headers=headers, json=body)
        if response.status_code >= 300:
            logging.warning("draft commit failed for %s: %s", job, response.text[:200])
            return ""
    return path


def _archived(message: str, path: str) -> str:
    if path:
        return f"{message}\nArchive: {path}"
    return message


def _key_missing(job: str, keys: list[str]) -> str:
    listing = ", ".join(keys)
    return (
        f"{job} approved, par publish nahi hua: {listing} key(s) missing hai. "
        "Repo Settings > Secrets > Actions me add karo, agli approval pe live chalega."
    )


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
            "published": True,
        }
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        article_url = response.json().get("url", "dev.to")
    path = await _archive(proposal)
    return _archived(f"dev.to pe publish ho gaya: {article_url}", path)


async def exec_bluesky(proposal: Proposal) -> str:
    keys = _missing(["BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"])
    if keys:
        await _archive(proposal)
        return _key_missing("Bluesky", keys)
    text = proposal.payload.get("content", proposal.body)[:300]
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
    path = await _archive(proposal)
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
        "body": proposal.payload.get("content", proposal.body),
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
    await bot.send_message(chat_id=channel, text=text[:4000])
    return f"Channel pe post ho gaya: {channel}"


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
    keys = _missing(["AMAZON_PARTNER_TAG"])
    if keys:
        await _archive(proposal)
        return _key_missing("Amazon Associates", keys)
    path = await _archive(proposal)
    return _archived(
        f"Deal draft ready hai (tag: {config.AMAZON_PARTNER_TAG}). "
        "Channel pe post karne ke liye telegram_channel approval do ya is draft ko use karo.",
        path,
    )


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
    headers = {"Authorization": _tumblr_auth_header("POST", url, body)}
    path = await _archive(proposal)
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(url, data=body, headers=headers)
    if resp.status_code in (200, 201):
        post_id = resp.json().get("response", {}).get("id")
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
    "rapidapi": (
        "1) rapidapi.com/hub -> Add New API\n"
        "2) Endpoint + docs copy-paste karo\n"
        "3) Free + $5/mo tier -> Publish\n"
        "Payout: subscribers -> bank transfer"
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

MANUAL_CLICK_JOBS = {"itchio", "rapidapi"}


def _manual_click_note(job: str) -> str:
    if job not in MANUAL_CLICK_JOBS:
        return ""
    return (
        "[1-CLICK MANUAL] Bot ne sab kuch bana diya hai. "
        "Tumhe sirf ye final click karna hai:\n"
        + PUBLISH_GUIDES.get(job, "")
    )


async def exec_apify(proposal: Proposal) -> str:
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
                return _archived(f"Apify actor pehle se hai par lookup fail ({lst.status_code}). Draft safe: {path}", path)
        elif resp.status_code not in (200, 201):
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
            return _archived(f"Apify version upload fail ({ver.status_code}): {ver.text[:150]} Draft safe: {path}", path)
        build = await client.post(
            f"https://api.apify.com/v2/acts/{actor_id}/builds",
            headers=headers,
            params={"version": "0.1"},
        )
    if build.status_code in (200, 201):
        return _archived(
            f"Apify actor ZERO-CLICK deploy ho gaya! Build chalu hai. "
            f"Console: https://console.apify.com/actors/{actor_id} "
            f"(har run pe usage income — payout: Settings -> Billing -> PayPal)",
            path,
        )
    return _archived(f"Apify build trigger fail ({build.status_code}): {build.text[:150]} Actor+code upload ho gaya tha, manual build karlo. Draft safe: {path}", path)


async def exec_mini_app(proposal: Proposal) -> str:
    path = await _archive(proposal)
    if not config.MINI_APP_URL:
        guide = (
            "[1-CLICK MANUAL] Mini App ka code bot bana dega. "
            "Jab URL ready ho, MINI_APP_URL secret me daalo — "
            "bot menu button KHUD attach kar dega, tumhara koi click nahi."
        )
        return _archived(f"Mini App milestone draft saved.\n\n{guide}", path)
    bot = _bot()
    if bot is None:
        return _archived("Bot instance nahi mila, baad me dobara try hoga.", path)
    from telegram import MenuButtonWebApp, WebAppInfo

    await bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(text="Open App", web_app=WebAppInfo(url=config.MINI_APP_URL))
    )
    return _archived(
        f"Mini App menu button KHUD attach ho gaya (zero click!). URL: {config.MINI_APP_URL}",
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


async def exec_printify(proposal: Proposal) -> str:
    keys = _missing([])
    if not config.PRINTIFY_TOKEN:
        await _archive(proposal)
        return _key_missing("Printify", ["PRINTIFY_TOKEN"])
    headers = {"Authorization": f"Bearer {config.PRINTIFY_TOKEN}"}
    async with httpx.AsyncClient(timeout=60) as client:
        shops = await client.get("https://api.printify.com/v1/shops.json", headers=headers)
        shops.raise_for_status()
        shop_list = shops.json()
        if not shop_list:
            path = await _archive(proposal)
            return _archived("Printify token sahi hai par koi shop nahi mila — Pop-Up Store on karo.", path)
        shop = shop_list[0]
        shop_id = config.PRINTIFY_SHOP_ID or str(shop["id"])
        products = await client.get(
            f"https://api.printify.com/v1/shops/{shop_id}/products.json?limit=20",
            headers=headers,
        )
        products.raise_for_status()
        live = [p["title"] for p in products.json().get("data", [])]
    listing = proposal.payload.get("content", proposal.body)
    path = await _archive(proposal)
    summary = (
        f"Printify shop '{shop.get('title')}' connected — {len(live)} live products.\n"
        "New listing plan approved:\n" + listing[:300]
    )
    return _archived(summary, path)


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
    published = product.get("published")
    warning = data.get("warning") or product.get("warning")
    url = product.get("short_url") or product.get("preview_url") or ""
    sales_note = f"Sales ab tak: {len(sales)}, ${total:.2f}. "
    if published:
        return _archived(
            f"Gumroad product ZERO-CLICK LIVE ho gaya! 🎉 {url} {sales_note}Draft backup: {path}",
            path,
        )
    note = f" Warning: {warning}" if warning else ""
    return _archived(
        f"Gumroad product ban gaya (draft me hai){note}. "
        f"Payout method connect karke PUT /products/:id/enable ya dashboard se publish karo. "
        f"{sales_note}Draft backup: {path}",
        path,
    )


EXECUTORS = {
    "telegraph": exec_telegraph,
    "printify": exec_printify,
    "gumroad": exec_gumroad,
    "devto": exec_devto,
    "bluesky": exec_bluesky,
    "wordpress": exec_wordpress,
    "buttondown": exec_buttondown,
    "telegram_channel": exec_telegram_channel,
    "stars_paid_media": exec_stars_channel,
    "star_subscriptions": exec_stars_channel,
    "affiliate_deals": exec_affiliate,
    "tumblr": exec_tumblr,
    "mini_app": exec_mini_app,
    "apify": exec_apify,
}
DRAFT_EXECUTOR = exec_draft

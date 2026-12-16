"""R251 SETUP — WordPress pe Privacy Policy page (Pinterest API reapply ke liye).

Ek hi baar banata hai (idempotent): pehle check karta hai ki 'privacy' slug wala
page already hai; nahi hai to bana deta hai existing WORDPRESS_ACCESS_TOKEN se.
Pinterest Trial access ke liye privacy policy link zaroori hai (common denial reason).
"""

import os

import httpx

CONTENT = """<h2>Privacy Policy — Saanchit Agents</h2>
<p>We access Pinterest data only with your explicit OAuth permission, only to read
your own boards and pins and to publish pins after your manual approval of each pin.</p>
<p>We do not store Pinterest data, do not share it with third parties, never ask for
passwords or cookies, and do not use Pinterest data to train AI models.</p>
<p>Contact: <a href="https://t.me/saanchitagents">@saanchitagents</a> (Telegram)</p>"""


def page_exists(site: str, headers: dict) -> bool:
    res = httpx.get(
        f"https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts",
        params={"type": "page", "search": "Privacy Policy", "number": 10},
        headers=headers,
        timeout=30,
    )
    if res.status_code != 200:
        return False
    for post in res.json().get("posts") or []:
        if str(post.get("title", "")).strip().lower() == "privacy policy":
            return True
    return False


def create_page(site: str, headers: dict) -> tuple[bool, str]:
    res = httpx.post(
        f"https://public-api.wordpress.com/rest/v1.1/sites/{site}/posts/new",
        headers=headers,
        data={
            "type": "page",
            "title": "Privacy Policy",
            "content": CONTENT,
            "status": "publish",
        },
        timeout=30,
    )
    if res.status_code in (200, 201):
        body = res.json()
        return True, str(body.get("URL") or body.get("short_URL") or "created")
    return False, f"HTTP {res.status_code}: {res.text[:150]}"


def main() -> None:
    site = (os.getenv("WORDPRESS_SITE_URL") or "").replace("https://", "").replace("http://", "").strip("/")
    token = os.getenv("WORDPRESS_ACCESS_TOKEN") or ""
    if not site or not token:
        print("privacy-page-setup: skip (WORDPRESS_SITE_URL/ACCESS_TOKEN missing)")
        return
    headers = {"Authorization": f"Bearer {token}"}
    try:
        if page_exists(site, headers):
            print("privacy-page-setup: already exists - skip")
            return
        ok, info = create_page(site, headers)
        print(f"privacy-page-setup: {'OK ' + info if ok else 'FAIL ' + info}")
    except Exception as exc:
        print(f"privacy-page-setup: fail {type(exc).__name__}: {str(exc)[:120]}")


if __name__ == "__main__":
    main()

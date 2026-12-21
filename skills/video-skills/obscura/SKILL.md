---
name: obscura
description: Render public JavaScript pages for clipping source discovery when plain HTTP cannot read them. Use only for public pages and never to bypass access controls or bot protections.
source: https://github.com/h4ckf0r0day/obscura
---

# Obscura

## Capabilities
- Render JavaScript pages without a full Chromium process.
- Fetch, scrape, evaluate, screenshot, and export public pages.
- Expose a Chrome DevTools Protocol endpoint for Puppeteer or Playwright.

## Bot rules
- Use only for public campaign or source pages needed for clipping.
- Never use stealth transport, residential proxies, IP rotation, CAPTCHA solving, or anti-bot bypass.
- Never use logged-in sessions or imported cookies.
- If Cloudflare, RequestBlocked, or another access control appears, stop and use official RSS, API, or a manual source instead.

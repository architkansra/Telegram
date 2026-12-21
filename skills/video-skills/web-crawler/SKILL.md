---
name: web-crawler
description: Public web page and video metadata extraction for clipping research through owner-approved read-only crawling APIs.
source: https://skills.sh/starchild-ai-agent/official-skills/web-crawler
---

# Web Crawler

## Capabilities
- Read public article text and public video metadata through approved crawling APIs.
- Prefer official APIs, existing direct HTTP, and RSS before adding another crawler.

## Bot rules
- Owner approval is required before installing or running a crawler or using a paid API.
- Use only owner-configured API keys; never inject third-party proxy credentials or hard-code secrets.
- No paywall, login, archive, CAPTCHA, proxy, or access-control bypass; stop on 403 or Cloudflare responses.
- Failed installation or execution must be uninstalled and rolled back before trying another fallback.

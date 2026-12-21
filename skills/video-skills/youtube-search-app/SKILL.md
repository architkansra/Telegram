---
name: youtube-search-app
description: YouTube search, preview, filtering, and download-queue workflow for the Telegram clipping bot. Use when search results need ranking or preview metadata before a clip is made.
source: https://github.com/Z-42/youtube-search-app
---

# YouTube Search App

## Capabilities
- Search YouTube with keyword filters.
- Rank results by relevance, date, views, or duration.
- Preview candidates before download.
- Queue selected videos for clipping.

## Bot rules
- The Telegram bot uses the search and metadata workflow; the desktop GUI is not required.
- Preview or select a result before sending it to `clip_pipeline`.
- Do not bypass campaign approval, compliance, or owner dry-run gates.
- Keep downloads bounded and avoid keep-alive processes.

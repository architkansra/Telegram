---
name: youtube-search-downloader
description: Search YouTube by video title or keyword and prepare matching public videos for the Telegram clipping pipeline. Use when a joined campaign needs source videos but has no direct URL.
source: https://github.com/calvintvu/youtube-search-downloader
---

# YouTube Search Downloader

## Capabilities
- Search YouTube by title or keyword.
- Return video ID, title, and watch URL.
- Feed matching public videos into `source_capture` and `clip_pipeline`.

## Bot rules
- Use only for joined, eligible campaigns.
- Run at most one name search per bot cycle.
- Return at most three results per search.
- Skip private, unavailable, or irrelevant results.
- Keep the existing campaign compliance and `#ad` caption checks mandatory.

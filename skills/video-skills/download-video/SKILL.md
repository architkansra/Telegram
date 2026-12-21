---
name: download-video
description: Multi-platform public video download fallback using yt-dlp for YouTube, Bilibili, TikTok, Twitch, X, and other supported sites.
source: https://skills.sh/feiskyer/video-skills/download-video
---

# Download Video

## Capabilities
- Probe public video metadata across yt-dlp-supported platforms.
- Download only owner-approved public sections for clipping.

## Bot rules
- Reuse existing yt-dlp and ffmpeg dependencies; owner approval is required before installing requirements or running the skill.
- Public read-only access only; no cookies, login, proxies, IP rotation, or access-control bypass.
- Prefer `universal-video` for metadata and `yt-dlp` for bounded clipping.
- Stop on unsupported domains, platform blocks, or compliance concerns, and roll back failed installations.

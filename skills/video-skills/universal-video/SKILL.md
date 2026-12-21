---
name: universal-video
description: Universal public-video metadata and clipping support across yt-dlp-supported platforms including YouTube, Instagram, TikTok, X, Kick, Twitch, Facebook, Vimeo, Dailymotion, Reddit, Streamable, Odysee, and Rumble.
source: https://github.com/yt-dlp/yt-dlp
---

# Universal Video

## Capabilities
- Probe public video metadata without downloading using `yt-dlp --skip-download`.
- Capture videos from multiple platforms through one universal engine.
- Reuse the existing partial-download and ffmpeg clipping pipeline.

## Bot rules
- Public read-only access only; no login, cookies, or access-control bypass.
- Keep metadata probes bounded and skip unsupported or blocked URLs.
- Campaign compliance and `#ad` checks remain mandatory.

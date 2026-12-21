---
name: youtube-downloader
description: YouTube and public HLS video and audio download workflow using yt-dlp and ffmpeg for bounded clipping.
source: https://skills.sh/fernandezbaptiste/claude-code-skills/youtube-downloader
mirror: https://skills.sh/nguyendinhquocx/code-ai/youtube-downloader
---

# YouTube Downloader

## Capabilities
- Download bounded public YouTube or HLS sections with the existing yt-dlp and ffmpeg workflow.
- Reuse the current 720p limit and vertical clipping pipeline.

## Bot rules
- Use existing dependencies; owner approval is required before installing anything new.
- Public content only; no browser cookies, PO token providers, authentication headers, or protected-content workarounds.
- Keep campaign compliance and owner dry-run gates mandatory.
- On failure, roll back new installations and use the existing `yt-dlp` or `universal-video` fallback.

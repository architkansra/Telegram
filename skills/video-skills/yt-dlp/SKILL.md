---
name: yt-dlp
description: Command-line YouTube search, metadata extraction, partial download, and ffmpeg clipping for the Telegram bot. Use for name search, video sections, format selection, and vertical clip generation.
source: https://github.com/yt-dlp/yt-dlp
---

# yt-dlp

## Capabilities
- Search with YouTube search queries.
- Extract video ID, title, URL, and upload metadata.
- Download only a requested section instead of the full video.
- Select bounded video formats and pass sections to ffmpeg.

## Bot rules
- Use the existing `yt-dlp` and `imageio-ffmpeg` dependencies.
- Keep downloads at most 720p and use partial sections for clipping.
- Use ffmpeg for the existing 1080x1920 vertical crop.
- Fail closed when ffmpeg, network access, or campaign compliance is unavailable.

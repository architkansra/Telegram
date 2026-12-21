---
name: bilibili-video-download
description: Bilibili public video metadata and bounded downloads through yutto for the clipping workflow.
source: https://skills.sh/yutto-dev/yutto/bilibili-video-download
---

# Bilibili Video Download

## Capabilities
- Resolve a public Bilibili URL or video ID for clipping research.
- Check yutto and ffmpeg prerequisites and download only requested public sections.

## Bot rules
- Owner approval is required before installing yutto or running a download.
- Public videos only; no QR login, auth.toml editing, cookies, or access to private or paid content.
- Require an exact URL or video ID and output directory, and keep downloads bounded.
- On failure, uninstall and roll back new installations before using `universal-video` or a manual source.

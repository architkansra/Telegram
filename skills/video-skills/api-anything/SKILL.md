---
name: api-anything
description: Read public web data as JSON for clipping research, including YouTube search, using plain-HTTP tier only. Use when yt-dlp search or direct page reads fail.
source: https://github.com/goodnight000/api-anything
---

# API Anything

## Capabilities
- Call public website operations as JSON through the CLI or existing `anything_api.call` wrapper.
- Search YouTube with the `search` operation and return video ID, title, and channel metadata.
- Filter fields and cache successful reads.

## Bot rules
- Use only tier 1 plain HTTP through the existing `anything_api.call` wrapper.
- Reads only: no browser tier, imported cookies, sign-in sessions, or writes.
- If a plain-HTTP read is blocked, stop instead of escalating to browser or stealth modes.
- Keep clipping searches bounded and reuse cached results.

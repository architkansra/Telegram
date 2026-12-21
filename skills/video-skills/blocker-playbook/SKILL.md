---
name: blocker-playbook
description: Clipping blocker recovery playbook for ffmpeg, yt-dlp cookies, YouTube blocks, Instagram login redirects, TikTok/Kick/Twitch capture, reachclipping, and git state-sync failures. Use failure-specific safe fallbacks and owner-approved skill discovery.
source: https://skills.sh
---

# Clipping Blocker Playbook

## Blocker rules
- **ffmpeg missing or exit 222:** use the `imageio-ffmpeg` fallback and keep the workflow ffmpeg install step. Candidate skills: `heygen-com/hyperframes/media-use`, `zc277584121/marketing-skills/raw-video-processing`, `curiositech/some_claude_skills/video-processing-editing`.
- **yt-dlp cookie or impersonation errors:** prefer official RSS, YouTube Data API, or `api-anything` tier 1. Candidate skills: `franciscobmacedo/postreef-skills/yt-dlp-troubleshooting`, `mrfrazsultan/ytdlp-skill/yt-dlp`. Never use stealth browser or anti-bot bypass.
- **YouTube 403/429:** use cooldown, cache, and official RSS. No reliable external skill was found; do not use proxies or IP rotation.
- **Instagram login redirect:** use `api-anything` tier 1 or a manual public source. Review candidates such as `postplusai/postplus-skills/instagram-research` before approval.
- **TikTok/Kick/Twitch:** use `universal-video` and `yt-dlp`; use `streamlink` only for public live streams after owner approval. Avoid scraping or access-control bypass skills.
- **X/Twitter:** direct video URLs only; otherwise use a manual source.
- **reachclipping:** parse public resource cards; if a JS wall appears, use a manual source.
- **Git state-sync conflict:** use `state_guard` validation and current-branch commits. Candidate skills: `mattpocock/skills/resolving-merge-conflicts`, `mattpocock/skills/git-guardrails-claude-code`.
- **Workflow timeout:** keep one-shot CLI execution bounded and commit `drafts/clips/`.

## Discovery rule
Use `skill_discovery.find_skills` for the exact failure. Candidates are suggestions only; owner approval is required before install or run, and failed skills must be uninstalled.

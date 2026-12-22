"""Three-phase clipping team: fallback, council, discovery."""

import asyncio

_running: set[str] = set()

COUNCIL_SKILLS = (
    "yt-dlp",
    "api-anything",
    "obscura",
    "reverse-api-engineer",
    "skills-cli",
    "youtube-search-downloader",
    "youtube-search-app",
    "universal-video",
    "streamlink",
    "scraping-tiktok-videos-by-hashtag",
    "tiktok-scraper",
    "web-crawler",
    "bilibili-video-download",
    "youtube-downloader",
    "download-video",
    "blocker-playbook",
    "ultimate-browsing",
    "tiktok",
    "how-to-download-twitch-videos",
    "youtube-downloader-skillsafe",
    "youtube-downloader-code-ai",
)


async def _alternate_videos(video: dict, limit: int = 3) -> list[dict]:
    import source_capture

    query = str(video.get("title") or video.get("video_id") or "").strip()
    if not query:
        return []
    try:
        videos = source_capture.search_youtube(query, limit)
        if not videos:
            videos = await source_capture.search_youtube_api_anything(query, limit)
    except Exception:
        return []
    current = str(video.get("video_id") or "")
    return [item for item in videos if str(item.get("video_id") or "") != current]


async def _council_plan(obstacle: str, campaign: dict, video: dict) -> dict:
    import llm
    import skill_loader

    skills = [
        f"[{name}]\n{text}"
        for name, text in skill_loader.load_many(COUNCIL_SKILLS)
    ]
    question = (
        f"Clipping obstacle: {obstacle}\n"
        f"Campaign: {campaign.get('brand', '')}\n"
        f"Video: {video.get('title', '')}\n\n"
        "Available skills:\n"
        + "\n\n".join(skills)
        + "\n\nGive a safe fallback plan in priority order. Do not install or run new skills without owner approval."
    )
    try:
        return await llm.council(
            question,
            system="You are a clipping team council. Choose safe public/read-only fallbacks and explain the next step.",
        )
    except Exception:
        return {"answers": {}}


async def team_solve(obstacle: str, campaign: dict, video: dict) -> dict:
    key = str(video.get("video_id") or obstacle)
    if key in _running:
        return {"skipped": True}
    _running.add(key)
    try:
        import clip_pipeline
        import errorbox
        import skill_discovery

        for alt in await _alternate_videos(video):
            try:
                fallback = await asyncio.to_thread(clip_pipeline.make_clip, campaign, alt, True)
            except Exception:
                fallback = None
            if fallback:
                errorbox.record_event("clip_team", "fallback", f"{alt.get('video_id')} -> {fallback.get('out')}")
                return {"fallback": fallback, "council": {}, "candidates": []}
        council = await _council_plan(obstacle, campaign, video)
        if council.get("answers"):
            errorbox.record_event("clip_team", "council", str(council["answers"])[:200])
        candidates = skill_discovery.record_candidates(obstacle, work="clip_team")
        return {"fallback": None, "council": council, "candidates": candidates}
    finally:
        _running.discard(key)

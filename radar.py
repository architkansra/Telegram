import logging
import re
from datetime import datetime, timedelta, timezone

import httpx

import config

_RADAR_CACHE = {"at": 0.0, "topics": []}
CACHE_TTL = 1500
SOURCE_TIMEOUT = 20

FALLBACK_TOPICS = [
    "AI tools for passive income",
    "AI agents for automating a business",
    "Best free side hustles this year",
    "Automating content creation with AI",
    "Digital products that sell on autopilot",
]


def _clean(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text).replace("&amp;", "&").replace("&#39;", "'").replace("&quot;", '"').strip()


def _source_blocked(name: str, status: int) -> None:
    import errorbox

    errorbox.record_event("radar_source", name, f"non-200 ({status}) - ye source is run me khali rahega")


async def _google_news(client) -> list[str]:
    try:
        response = await client.get(
            "https://news.google.com/rss/search?q=AI+OR+%22make+money+online%22+OR+automation+when:2d&hl=en-IN&gl=IN&ceid=IN:en"
        )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("news", response.status_code)
        return []
    titles = re.findall(r"<title>(.*?)</title>", response.text, re.S)
    return [_clean(t) for t in titles[1:8] if len(_clean(t)) > 25]


async def _hacker_news(client) -> list[str]:
    try:
        response = await client.get(
            "https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=8"
        )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("hn", response.status_code)
        return []
    hits = response.json().get("hits", [])
    return [_clean(h.get("title", "")) for h in hits if len(h.get("title", "")) > 25][:6]


async def _google_trends(client) -> list[str]:
    try:
        response = await client.get("https://trends.google.com/trending/rss?geo=IN")
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("trends", response.status_code)
        return []
    titles = re.findall(r"<title>(.*?)</title>", response.text, re.S)
    return [_clean(t) for t in titles[1:8] if len(_clean(t)) > 20][:6]


async def _reddit(client) -> list[str]:
    topics = []
    for sub in ("SideHustle", "passive_income", "artificial"):
        try:
            response = await client.get(f"https://www.reddit.com/r/{sub}/top/.rss?t=day")
            if response.status_code != 200:
                _source_blocked(f"reddit/{sub}", response.status_code)
                continue
            titles = re.findall(r"<title[^>]*>(.*?)</title>", response.text, re.S)
            topics.extend(_clean(t) for t in titles[1:4] if len(_clean(t)) > 25)
        except Exception:
            continue
    return topics[:6]


async def _devto(client) -> list[str]:
    try:
        response = await client.get("https://dev.to/api/articles?top=1&per_page=8")
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("devto", response.status_code)
        return []
    articles = response.json()
    return [
        f"{a.get('title', '')} [{a.get('tag_list', [''])[0]}]"
        for a in articles
        if len(a.get("title", "")) > 25
    ][:5]


async def _github_trending(client) -> list[str]:
    headers = {}
    if config.GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {config.GITHUB_TOKEN}"
    since = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")
    try:
        response = await client.get(
            f"https://api.github.com/search/repositories?q=created:>={since}&sort=stars&order=desc&per_page=6",
            headers=headers,
        )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("github", response.status_code)
        return []
    repos = response.json().get("items", [])
    return [
        f"trending tool: {r.get('name', '')} — {str(r.get('description', ''))[:70]}"
        for r in repos
        if r.get("name")
    ][:5]


async def _github_open_source(client) -> list[str]:
    try:
        response = await client.get(
            "https://api.github.com/search/repositories?q=topic:ai-tools+license:mit&sort=stars&order=desc&per_page=6",
            headers={"Accept": "application/vnd.github+json"},
        )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("github-open-source", response.status_code)
        return []
    lines = []
    for repo in response.json().get("items", []):
        if not isinstance(repo, dict) or repo.get("archived") or repo.get("fork") or not repo.get("license"):
            continue
        name = repo.get("full_name") or repo.get("name")
        if not name:
            continue
        description = str(repo.get("description") or "")[:90]
        suffix = f" — {description}" if description else ""
        lines.append(f"open-source candidate: {name}{suffix}")
    return lines[:5]


async def _arxiv(client) -> list[str]:
    try:
        response = await client.get(
            "https://export.arxiv.org/api/query?search_query=cat:cs.AI&start=0&max_results=5&sortBy=submittedDate&sortOrder=descending"
        )
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"source fetch fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []
    if response.status_code != 200:
        _source_blocked("arxiv", response.status_code)
        return []
    titles = re.findall(r"<title>(.*?)</title>", response.text, re.DOTALL)
    return [f"arxiv: {_clean(title)}" for title in titles[1:6] if len(_clean(title)) > 10]


async def _trendengine(client) -> list[str]:
    try:
        import trend_engine

        return await trend_engine.collect_trends()
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"trend engine fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []


async def _anything(client) -> list[str]:
    try:
        import anything_api

        return await anything_api.radar_lines()
    except Exception as exc:
        import errorbox

        errorbox.record_error(
            "radar",
            f"anything-api fail: {type(exc).__name__}: {str(exc)[:100]}",
            heal="agle cycle me dobara try hoga",
        )
        return []


SOURCES = [
    ("news", _google_news),
    ("hn", _hacker_news),
    ("trends", _google_trends),
    ("reddit", _reddit),
    ("devto", _devto),
    ("github", _github_trending),
    ("github_open_source", _github_open_source),
    ("arxiv", _arxiv),
    ("trendkeys", _trendengine),
    ("anything", _anything),
]


def _score_topics(buckets: dict[str, list[str]]) -> list[str]:
    counts: dict[str, int] = {}
    for topics in buckets.values():
        for topic in topics:
            key = topic[:60].lower()
            counts[key] = counts.get(key, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    seen = set()
    ordered = []
    for key, _ in ranked:
        for topics in buckets.values():
            for topic in topics:
                if topic[:60].lower() == key and topic not in seen:
                    seen.add(topic)
                    ordered.append(topic)
    for topics in buckets.values():
        for topic in topics:
            if topic not in seen and len(ordered) < 18:
                seen.add(topic)
                ordered.append(topic)
    return ordered[:15]


async def trending_topics(limit: int = 15, refresh: bool = False) -> list[str]:
    now = datetime.now(timezone.utc).timestamp()
    if not refresh and _RADAR_CACHE["topics"] and now - _RADAR_CACHE["at"] < CACHE_TTL:
        return _RADAR_CACHE["topics"][:limit]
    buckets: dict[str, list[str]] = {}
    try:
        async with httpx.AsyncClient(
            timeout=SOURCE_TIMEOUT,
            follow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0 (compatible; SaanchitAgents/1.0; +https://t.me/saanchitagents)"},
        ) as client:
            import asyncio

            async def run(name, fn):
                try:
                    return name, await fn(client)
                except Exception as exc:
                    logging.warning("radar source %s fail: %s", name, exc)
                    import errorbox

                    errorbox.record_error("radar", f"source {name} fail: {exc}")
                    return name, []

            results = await asyncio.gather(*(run(name, fn) for name, fn in SOURCES))
        for name, topics in results:
            if topics:
                buckets[name] = topics
        logging.info("radar sources: %s", {k: len(v) for k, v in buckets.items()})
    except Exception as exc:
        logging.warning("radar fetch fail: %s", exc)
        import errorbox

        errorbox.record_error("radar", f"fetch fail: {exc}")
    topics = _score_topics(buckets) or FALLBACK_TOPICS
    _RADAR_CACHE["at"] = now
    _RADAR_CACHE["topics"] = topics
    _RADAR_CACHE["sources"] = len(buckets)
    return topics[:limit]


async def research_brief() -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    topics = await trending_topics()
    if topics == FALLBACK_TOPICS:
        return ""
    live = _RADAR_CACHE.get("sources", 0)
    lines = [f"Research brief ({today}) — live from {live} source{'s' if live != 1 else ''}:"]
    for index, topic in enumerate(topics[:8], 1):
        lines.append(f"{index}. {topic}")
    return "\n".join(lines)

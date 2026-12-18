"""R289 WEB RADAR — offline brains ke liye public no-auth internet context.

Idea: offline brain ka DIMAAG offline rahe (koi model/account nahi), par AANKHEIN
internet pe — public zero-permission sources se fresh facts laa kar prompt me inject.
Sab sources: no API key, no signup, public endpoints. Fail = khali string, kabhi crash nahi.

Sources:
  1. Wikipedia REST summary   — topic ka pakka fact
  2. Google News RSS          — aaj ki headlines
  3. Hacker News (Algolia)    — tech discussion titles
  4. Reddit public JSON       — community titles
"""

import asyncio
import os
import re
import time
from urllib.parse import quote

TTL = 1800
_MAX_CHARS = 1600
_FETCH_TIMEOUT = 6.0
_UA = "Mozilla/5.0 (compatible; SaanchitAgents/1.0)"
_cache: dict = {}

_STOP = {
    "this", "that", "with", "from", "your", "about", "into", "write", "make",
    "content", "post", "article", "karo", "banao", "please", "using", "should",
}


def _query_from(text: str) -> str:
    words = [w for w in re.findall(r"[a-zA-Z]{4,}", (text or "").lower()) if w not in _STOP]
    return " ".join(words[:6])


async def _get_json(url: str) -> dict | list:
    import httpx

    async with httpx.AsyncClient(timeout=_FETCH_TIMEOUT, headers={"User-Agent": _UA}) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.json()


async def _get_text(url: str) -> str:
    import httpx

    async with httpx.AsyncClient(timeout=_FETCH_TIMEOUT, headers={"User-Agent": _UA}) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.text


async def _wiki(query: str) -> str:
    topic = quote(query.split()[0].title() if query.split() else "")
    if not topic:
        return ""
    try:
        data = await _get_json(f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic}")
        extract = str(data.get("extract", "")).strip()
        return extract[:500]
    except Exception:
        return ""


async def _news(query: str) -> list:
    try:
        xml = await _get_text(f"https://news.google.com/rss/search?q={quote(query)}&hl=en-IN&gl=IN&ceid=IN:en")
        titles = re.findall(r"<title>(.*?)</title>", xml)[1:6]
        return [re.sub(r"&#?\w+;", "", t).strip() for t in titles]
    except Exception:
        return []


async def _hn(query: str) -> list:
    try:
        data = await _get_json(f"https://hn.algolia.com/api/v1/search?query={quote(query)}&tags=story&hitsPerPage=5")
        return [str(h.get("title", "")).strip() for h in data.get("hits", []) if h.get("title")]
    except Exception:
        return []


async def _reddit(query: str) -> list:
    try:
        data = await _get_json(f"https://www.reddit.com/search.json?q={quote(query)}&limit=5&sort=relevance")
        return [
            str(c.get("data", {}).get("title", "")).strip()
            for c in data.get("data", {}).get("children", [])
            if c.get("data", {}).get("title")
        ]
    except Exception:
        return []


async def fresh_context(prompt: str, max_chars: int = _MAX_CHARS) -> str:
    """Public sources se fresh context block — cached TTL 30 min. Fail-safe: kabhi exception nahi."""
    try:
        query = _query_from(prompt)
        if not query or len(query) < 6:
            return ""
        key = query.lower()
        now = time.time()
        hit = _cache.get(key)
        if hit and now - hit[0] < TTL:
            return hit[1]

        try:
            wiki, news, hn, reddit = await asyncio.gather(
                _wiki(query), _news(query), _hn(query), _reddit(query),
                return_exceptions=True,
            )
        except Exception:
            return ""
        wiki = wiki if isinstance(wiki, str) else ""
        news = news if isinstance(news, list) else []
        hn = hn if isinstance(hn, list) else []
        reddit = reddit if isinstance(reddit, list) else []

        parts = []
        if wiki:
            parts.append(f"FACT (Wikipedia): {wiki}")
        if news:
            parts.append("AAJ KI NEWS:\n" + "\n".join(f"- {t}" for t in news[:4]))
        if hn:
            parts.append("TECH DISCUSSION (HN):\n" + "\n".join(f"- {t}" for t in hn[:3]))
        if reddit:
            parts.append("COMMUNITY (Reddit):\n" + "\n".join(f"- {t}" for t in reddit[:3]))
        if not parts:
            _cache[key] = (now, "")
            return ""
        block = (
            "[FRESH WEB CONTEXT — public sources se abhi liya gaya. In facts ko use karo, "
            "kuch invent mat karo, aur content me specific detail banao:]\n"
            + "\n\n".join(parts)
        )
        block = block[:max_chars]
        _cache[key] = (now, block)
        return block
    except Exception:
        return ""


def cache_size() -> int:
    return len(_cache)

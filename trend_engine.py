import hashlib
import json
import os
import time
from datetime import datetime, timezone

import httpx

import config

STATE_DIR = os.path.join(config.STATE_DIR, "trend_engine")
LATEST_PATH = os.path.join(STATE_DIR, "latest.json")
TTL = 6 * 3600
TIMEOUT = 20
UA = "Mozilla/5.0 (compatible; SaanchitAgents/1.0; +https://t.me/saanchitagents)"

QUERIES = (
    "AI tools to make money online",
    "free automation tools trending",
    "AI side hustle trends",
)

_result_cache: dict = {"at": 0.0, "topics": [], "sources": {}}


def _qstash_note() -> None:
    try:
        import errorbox

        errorbox.record_event(
            "trend_engine",
            "qstash",
            "qstash queue hai search nahi - trend lane se skip (sahi use: webhooks, future)",
        )
    except Exception:
        pass


async def _tavily(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.post(
        "https://api.tavily.com/search",
        headers={"Authorization": f"Bearer {key}"},
        json={"query": query, "max_results": 5, "search_depth": "basic", "topic": "news"},
    )
    if response.status_code != 200:
        raise RuntimeError(f"tavily {response.status_code}")
    return [
        str(r.get("title", "")).strip()
        for r in (response.json().get("results") or [])
        if r.get("title")
    ]


async def _brave(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.get(
        "https://api.search.brave.com/res/v1/web/search",
        params={"q": query, "count": 5, "freshness": "pw"},
        headers={"X-Subscription-Token": key, "Accept": "application/json"},
    )
    if response.status_code != 200:
        raise RuntimeError(f"brave {response.status_code}")
    return [
        str(r.get("title", "")).strip()
        for r in ((response.json().get("web") or {}).get("results") or [])
        if r.get("title")
    ]


async def _exa(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.post(
        "https://api.exa.ai/search",
        headers={"x-api-key": key},
        json={"query": query, "numResults": 5, "type": "auto"},
    )
    if response.status_code != 200:
        raise RuntimeError(f"exa {response.status_code}")
    return [
        str(r.get("title", "")).strip()
        for r in (response.json().get("results") or [])
        if r.get("title")
    ]


async def _firecrawl(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    for version in ("v1", "v2"):
        response = await client.post(
            f"https://api.firecrawl.dev/{version}/search",
            headers={"Authorization": f"Bearer {key}"},
            json={"query": query, "limit": 5},
        )
        if response.status_code == 200:
            rows = response.json().get("data") or []
            titles = [str(r.get("title") or r.get("description") or "").strip() for r in rows]
            return [t for t in titles if t]
    raise RuntimeError(f"firecrawl {response.status_code}")


async def _linkup(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.post(
        "https://api.linkup.so/v1/search",
        headers={"Authorization": f"Bearer {key}"},
        json={"q": query, "depth": "standard", "outputType": "searchResults"},
    )
    if response.status_code != 200:
        raise RuntimeError(f"linkup {response.status_code}")
    out = []
    for r in response.json().get("results") or []:
        text = str(r.get("content") or "").strip()
        if not text:
            continue
        first = text.split("\n", 1)[0][:110]
        out.append(first if len(first) > 25 else text[:110])
    return out


async def _serpsearch(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.post(
        "https://api.serpsearch.com/v1/search",
        headers={"Authorization": f"Bearer {key}"},
        json={"q": query, "num": 5},
    )
    if response.status_code != 200:
        raise RuntimeError(f"serpsearch {response.status_code} (endpoint unverified - live log me check hoga)")
    data = response.json()
    rows = data.get("results") or data.get("organic") or []
    return [
        str(r.get("title", "")).strip()
        for r in rows
        if r.get("title")
    ]


async def _parallel(client: httpx.AsyncClient, key: str, query: str) -> list[str]:
    response = await client.post(
        "https://api.parallel.ai/v1beta/search",
        headers={"Authorization": f"Bearer {key}"},
        json={"query": query, "num_results": 5},
    )
    if response.status_code != 200:
        raise RuntimeError(f"parallel {response.status_code} (endpoint unverified - live log me check hoga)")
    data = response.json()
    rows = data.get("results") or data.get("search_results") or []
    out = []
    for r in rows:
        title = str(r.get("title") or "").strip()
        if not title:
            text = str(r.get("text") or r.get("content") or "").strip()
            title = text.split("\n", 1)[0][:110] if text else ""
        if title:
            out.append(title)
    return out


PROVIDERS = (
    ("tavily", _tavily),
    ("brave", _brave),
    ("exa", _exa),
    ("firecrawl", _firecrawl),
    ("linkup", _linkup),
    ("serpsearch", _serpsearch),
    ("parallel", _parallel),
)


def _provider_key(name: str) -> str:
    env_name = f"{name.upper()}_API_KEY"
    return getattr(config, env_name, "") or ""


def _load_persisted() -> None:
    try:
        with open(LATEST_PATH, encoding="utf-8") as handle:
            data = json.load(handle)
        if time.time() - float(data.get("at", 0)) < TTL and data.get("topics"):
            _result_cache["at"] = float(data.get("at", 0))
            _result_cache["topics"] = list(data.get("topics") or [])
            _result_cache["sources"] = dict(data.get("sources") or {})
    except Exception:
        pass


def _persist() -> None:
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        with open(LATEST_PATH, "w", encoding="utf-8") as handle:
            json.dump(
                {
                    "at": _result_cache["at"],
                    "topics": _result_cache["topics"],
                    "sources": _result_cache["sources"],
                },
                handle,
            )
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        entry = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "sources": _result_cache["sources"],
            "topics": _result_cache["topics"][:20],
        }
        with open(os.path.join(STATE_DIR, f"{today}.jsonl"), "a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry) + "\n")
    except OSError:
        pass


def _dedupe(topics: list[str]) -> list[str]:
    seen = set()
    out = []
    for topic in topics:
        clean = topic.strip()
        if len(clean) < 25:
            continue
        key = clean[:60].lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(clean)
    return out[:30]


async def collect_trends(refresh: bool = False) -> list[str]:
    if not refresh and _result_cache["topics"] and time.time() - _result_cache["at"] < TTL:
        return _result_cache["topics"]
    if not refresh and not _result_cache["topics"]:
        _load_persisted()
        if _result_cache["topics"] and time.time() - _result_cache["at"] < TTL:
            return _result_cache["topics"]
    if os.getenv("TREND_QSTASH_NOTED") != "1" and (config.QSTASH_TOKEN or config.QSTASH_API_KEY):
        os.environ["TREND_QSTASH_NOTED"] = "1"
        _qstash_note()

    topics: list[str] = []
    sources: dict[str, int] = {}
    async with httpx.AsyncClient(timeout=TIMEOUT, follow_redirects=True, headers={"User-Agent": UA}) as client:
        import asyncio

        async def run_one(name: str, fn, query: str):
            key = _provider_key(name)
            if not key:
                sources[name] = -1
                return
            try:
                found = await fn(client, key, query)
                sources[name] = sources.get(name, 0) + len(found)
                topics.extend(found)
            except Exception as exc:
                sources[name] = -1
                try:
                    import errorbox

                    errorbox.record_event(
                        "trend_engine",
                        name,
                        f"fail: {type(exc).__name__}: {str(exc)[:110]}",
                    )
                except Exception:
                    pass

        tasks = [run_one(name, fn, query) for name, fn in PROVIDERS for query in QUERIES]
        await asyncio.gather(*tasks)

    topics = _dedupe(topics)
    active = {k: v for k, v in sources.items() if v and v > 0}
    try:
        import errorbox

        errorbox.record_event(
            "trend_engine",
            "cycle",
            f"sources ok: {active or 'koi nahi (keys missing)'} | topics: {len(topics)}",
        )
    except Exception:
        pass
    _result_cache["at"] = time.time()
    _result_cache["topics"] = topics
    _result_cache["sources"] = sources
    _persist()
    return topics


async def research_lines(limit: int = 10) -> list[str]:
    topics = await collect_trends()
    return [f"[trend] {t}" for t in topics[:limit]]

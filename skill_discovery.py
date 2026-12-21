"""Read-only skill discovery for obstacle recovery."""

import time

import httpx

SEARCH_URL = "https://skills.sh/api/search"
CACHE_TTL = 6 * 3600
MAX_RESULTS = 5

_cache: dict[str, dict] = {}


def find_skills(query: str, limit: int = MAX_RESULTS) -> list[dict]:
    query = " ".join(str(query or "").split())[:120]
    if len(query) < 3:
        return []
    now = time.time()
    hit = _cache.get(query)
    if hit and now - hit["at"] < CACHE_TTL:
        return hit["res"]
    try:
        response = httpx.get(SEARCH_URL, params={"q": query}, timeout=15)
        response.raise_for_status()
        skills = response.json().get("skills") or []
        out = []
        for item in skills[:limit]:
            skill_id = str(item.get("id") or "").strip()
            name = str(item.get("name") or skill_id).strip()
            if not skill_id or not name:
                continue
            out.append({
                "name": name,
                "source": str(item.get("source") or "").strip(),
                "url": f"https://skills.sh/{skill_id}",
                "installs": item.get("installs") or 0,
            })
        _cache[query] = {"at": now, "res": out}
        return out
    except Exception:
        return []


def record_candidates(query: str, work: str = "skill_discovery") -> list[dict]:
    candidates = find_skills(query)
    if not candidates:
        return []
    try:
        import errorbox

        detail = "; ".join(f"{c['name']} {c['url']}" for c in candidates[:3])
        errorbox.record_event("skill_discovery", work, detail)
    except Exception:
        pass
    return candidates

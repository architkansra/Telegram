"""R248 ANYTHING-API — 122 sites / 373 reads, brains ke liye web-as-API.

Route decision (final, dobara NA khodna): api-anything READS ONLY.
- Sirf tier-1 (plain HTTP) calls - browser/sign-in tier kabhi nahi (writes + stealth = REJECT).
- Curated radar ops + generic call() jo brains/managers import kar sakte hain.
- TTL cache 6h (trend_engine jaisa), errorbox fail events, npx cold-start bounded.
"""

import asyncio
import json
import os
import time

CACHE_TTL = 6 * 3600
CALL_TIMEOUT = 75
MAX_TIER = 1

_cache: dict[str, dict] = {}

_RADAR_OPS = (
    ("hacker-news", "frontPage", None, "title"),
    ("hacker-news", "search", {"query": "AI side income"}, "title"),
    ("arxiv", "listRecent", {"category": "cs.AI"}, "title"),
)


async def call(site: str, op: str, args: dict | None = None, fields: str = "title", timeout: int = CALL_TIMEOUT) -> dict:
    """Ek read call. Returns CLI JSON: {"ok": bool, "data": [...], "reason"/"next" fail pe}."""
    key = f"{site}:{op}:{json.dumps(args or {}, sort_keys=True)}"
    hit = _cache.get(key)
    if hit and time.time() - hit["at"] < CACHE_TTL:
        return hit["res"]
    argv = ["npx", "-y", "api-anything", "call", site, op, "--max-tier", str(MAX_TIER)]
    if fields:
        argv += ["--fields", fields]
    for k, v in (args or {}).items():
        argv.append(f"{k}={v}")
    try:
        proc = await asyncio.create_subprocess_exec(
            *argv,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.DEVNULL,
        )
        stdout, _ = await asyncio.wait_for(proc.communicate(), timeout=timeout)
        text = stdout.decode("utf-8", "replace").strip()
        start = text.find("{")
        res = json.loads(text[start:]) if start >= 0 else {"ok": False, "reason": f"no json: {text[:80]}"}
    except asyncio.TimeoutError:
        res = {"ok": False, "reason": f"timeout {timeout}s"}
    except Exception as exc:
        res = {"ok": False, "reason": f"{type(exc).__name__}: {str(exc)[:90]}"}
    if res.get("ok"):
        _cache[key] = {"at": time.time(), "res": res}
    else:
        try:
            import errorbox

            errorbox.record_event(
                "anything_api",
                f"{site}:{op}",
                f"fail: {str(res.get('reason', ''))[:100]}",
            )
        except Exception:
            pass
    return res


def _titles(res: dict, cap: int = 6) -> list[str]:
    if not res.get("ok"):
        return []
    out = []
    for row in res.get("data") or []:
        title = str((row or {}).get("title") or "").strip()
        if title.startswith("Title: "):
            title = title[7:].strip()
        if title:
            out.append(title)
        if len(out) >= cap:
            break
    return out


async def radar_lines() -> list[str]:
    """Radar source: curated reads se topic lines, parallel, ek bhi fail ho to baaki chalte rahenge."""
    tasks = [call(site, op, args, fields) for site, op, args, fields in _RADAR_OPS]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    lines: list[str] = []
    for (site, op, _, _), res in zip(_RADAR_OPS, results):
        if isinstance(res, BaseException):
            continue
        for title in _titles(res):
            lines.append(f"anything {site}: {title}")
    return lines


if __name__ == "__main__":
    result = asyncio.run(radar_lines())
    print(json.dumps(result, indent=1))

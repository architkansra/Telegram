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
    _send_clip_message(candidates)
    return candidates


def _send_clip_message(candidates: list[dict]) -> None:
    try:
        import router

        lines = ["🧩 SKILL DISCOVERY — clipping obstacle", ""]
        for candidate in [c for c in candidates if c.get("source")][:3]:
            lines.append(f"• {candidate['name']}\n  /installskill {candidate['source']}@{candidate['name']}")
        if len(lines) > 2:
            lines += ["", "Owner approval ke baad hi install+run hoga. Task fail ho to auto uninstall."]
            router.send_lane("clips", "\n".join(lines))
    except Exception:
        pass


def _run_skill_command(argv: list[str]):
    import subprocess

    return subprocess.run(argv, capture_output=True, text=True, timeout=120)


def uninstall_skill(source: str, skill: str) -> dict:
    try:
        proc = _run_skill_command(["npx", "skills", "remove", source, "--skill", skill, "-y"])
        return {"ok": proc.returncode == 0, "returncode": proc.returncode}
    except Exception as exc:
        return {"ok": False, "reason": f"{type(exc).__name__}: {str(exc)[:120]}"}


def install_and_run(source: str, skill: str, approved: bool = False) -> dict:
    if not approved:
        return {"ok": False, "reason": "approval_required"}
    source = str(source or "").strip()
    skill = str(skill or "").strip()
    if not source or not skill or any(ch.isspace() for ch in source + skill):
        return {"ok": False, "reason": "invalid_target"}
    try:
        installed = _run_skill_command(["npx", "skills", "add", f"{source}@{skill}", "-y"])
        if installed.returncode != 0:
            return {"ok": False, "reason": "install_failed", "cleanup": uninstall_skill(source, skill)}
        used = _run_skill_command(["npx", "skills", "use", f"{source}@{skill}"])
        if used.returncode != 0:
            return {"ok": False, "reason": "run_failed", "cleanup": uninstall_skill(source, skill)}
        return {"ok": True, "reason": "installed_and_run"}
    except Exception as exc:
        return {"ok": False, "reason": f"{type(exc).__name__}: {str(exc)[:120]}", "cleanup": uninstall_skill(source, skill)}


def finish_skill(source: str, skill: str, success: bool) -> dict:
    if success:
        return {"ok": True, "kept": True}
    return {"ok": True, "uninstalled": uninstall_skill(source, skill)}

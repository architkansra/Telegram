"""R286 SKILL LOADER — SkillOpt self-evolution ka runtime half.

Har LLM subsystem (content, gate, council, humanizer, radar) apna
skill document yahan se uthata hai. Priority:
  1. state/skills/<name>.md   — SkillOpt training se evolve hua version (bot commit karta hai)
  2. skills/<name>/SKILL.md   — repo seed
  3. skills/video-skills/<name>/SKILL.md — clipping video seed
  4. fallback                 — code ka built-in prompt
Evolution half: scripts/evolve_skills.py (bounded edits + validation gate).
"""

import os
import time

_SKILL_TTL = 300
_MAX_CHARS = 2400
_cache: dict = {}
_mtimes: dict = {}

STATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "state")
SKILLS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skills")
VIDEO_SKILLS_SUBDIR = "video-skills"

SEEDS = {
    "content": (
        "Write like a practitioner who just did the thing, not a reporter. Rules: "
        "1) Open with the single most concrete detail you have — a number, a name, a price, a mistake. "
        "2) One idea per sentence; vary length hard (3-word punches next to 20-word thoughts). "
        "3) Ban AI tells: delve, landscape, moreover, furthermore, game-changer, unlock, leverage, robust, seamless, tapestry, 'In today's world'. "
        "4) Include one honest imperfection — a trade-off, a doubt, something that annoyed you. "
        "5) End with a takeaway the reader can act on today, not a summary. "
        "6) Match the input language; no emoji spam; no bullet walls — prose that breathes."
    ),
    "gate": (
        "You are judging content that is ABOUT to go public. Approve only if ALL hold: "
        "1) at least one concrete, specific, checkable detail (number/name/date/source) that generic AI could not invent; "
        "2) zero recycled structure (if you have seen this exact angle before, reject); "
        "3) a human wrote this — uneven rhythm, an opinion, an imperfection; "
        "4) the output is complete and usable for its platform. "
        "When unsure, reject with the ONE most fixable issue, stated so the next draft can pass."
    ),
    "council": (
        "You are one independent brain of an automated earning system. Report ONLY what you "
        "would stake your quota on: max 4 concrete suggestions, priority order, 1 line each. "
        "No generic advice ('post more', 'engage audience'). Each line must name a file, "
        "a state field, a work name, or a number. Name the single most broken thing first."
    ),
    "radar": (
        "Score opportunities on expected money per hour of attention, not on hype: payout "
        "rate and minimum-risk first, budget depth second, competition (other creators) "
        "third, platform fit fourth. Flag anything with a hard deadline under 60 minutes."
    ),
}


def _read(path: str) -> str:
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read().strip()
    except OSError:
        return ""


def load(name: str, fallback: str = "") -> str:
    """Skill document laao: evolved (state) > repo seed > embedded seed > fallback."""
    now = time.time()
    cached = _cache.get(name)
    if cached is not None and now - _mtimes.get(name, 0) < _SKILL_TTL:
        return cached

    evolved = _read(os.path.join(STATE_DIR, "skills", f"{name}.md"))
    if evolved:
        text = evolved
    else:
        text = _read(os.path.join(SKILLS_DIR, name, "SKILL.md"))
        if not text:
            text = _read(os.path.join(SKILLS_DIR, VIDEO_SKILLS_SUBDIR, name, "SKILL.md"))
    if not text:
        text = SEEDS.get(name, "")
    if not text and name == "humanizer":
        text = fallback
    if len(text) > _MAX_CHARS:
        text = text[:_MAX_CHARS]
    _cache[name] = text
    _mtimes[name] = now
    return text


def load_many(names, max_chars: int = 30000) -> list[tuple[str, str]]:
    """Load complete skill documents in order within a total prompt budget."""
    loaded = []
    total = 0
    for name in names:
        text = load(name)
        if not text or total + len(text) > max_chars:
            continue
        loaded.append((name, text))
        total += len(text)
    return loaded


def append(name: str, base_prompt: str, fallback: str = "") -> str:
    """Base system prompt ke end me skill jodo (agar skill khali ho to kuch nahi)."""
    skill = load(name, fallback=fallback)
    if not skill:
        return base_prompt
    return f"{base_prompt}\n\n[TRAINED SKILL — isko follow karo]\n{skill}"


def evolved_names() -> list:
    """Kaunse skills ne training se evolve kiya hai (state/skills/ me hain)."""
    folder = os.path.join(STATE_DIR, "skills")
    try:
        return sorted(f[:-3] for f in os.listdir(folder) if f.endswith(".md"))
    except OSError:
        return []

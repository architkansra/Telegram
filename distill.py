"""R290 DISTILLATION ENGINE — online brains se offline brains ka gurudakshina.

Sapna: offline brain duniya ke sabse smart offline brains me bane. Do fuel:
  1. LESSONS  — online brains ki GATE-PASS winning outputs harvest karo, ek
     online brain se unki common techniques nikalwao → state/knowledge/lessons.md
  2. TECH BRIEF — har din web_radar se tech/AI news kheencho, "aaj ke smartest
     models kya kar rahe" ka brief → state/knowledge/tech_brief.md
Phir dono brain() ke offline paths me inject — offline brain ko pata hi nahi
chalta ki wo college se nikla hai, sirf syllabus roz update hota hai.

Sab bounded: pairs 200 lines, lessons/brief 2400 chars, gates 6h/24h.
Fail = silently skip, kabhi pipeline nahi rokta.
"""

import asyncio
import json
import os
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KNOW_DIR = os.path.join(BASE_DIR, "state", "knowledge")
PAIRS_PATH = os.path.join(KNOW_DIR, "pairs.jsonl")
LESSONS_PATH = os.path.join(KNOW_DIR, "lessons.md")
BRIEF_PATH = os.path.join(KNOW_DIR, "tech_brief.md")

_MAX_PAIRS = 200
_MAX_DOC = 2400
_DISTILL_GATE = 6 * 3600
_TECH_GATE = 24 * 3600
_BLOCK_TTL = 300
_cache = {"block": "", "block_ts": 0.0}
_state = {"last_distill": 0.0, "last_tech": 0.0}


def _load_state() -> dict:
    try:
        with open(os.path.join(KNOW_DIR, "distill_state.json"), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return dict(_state)


def _save_state() -> None:
    os.makedirs(KNOW_DIR, exist_ok=True)
    try:
        with open(os.path.join(KNOW_DIR, "distill_state.json"), "w", encoding="utf-8") as fh:
            json.dump(_state, fh)
    except OSError:
        pass


def record_pair(work: str, content: str, source: str = "online") -> None:
    """Gate-pass winning output capture — kal ka offline brain isi se seekhega."""
    if not content or len(content.strip()) < 200:
        return
    os.makedirs(KNOW_DIR, exist_ok=True)
    entry = {
        "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "work": (work or "work")[:40],
        "source": source,
        "content": content.strip()[:1600],
    }
    lines = []
    try:
        with open(PAIRS_PATH, encoding="utf-8") as fh:
            lines = [ln for ln in fh.read().splitlines() if ln.strip()]
    except OSError:
        lines = []
    lines = [ln for ln in lines if ln != json.dumps(entry, ensure_ascii=False)]
    lines.append(json.dumps(entry, ensure_ascii=False))
    if len(lines) > _MAX_PAIRS:
        lines = lines[-_MAX_PAIRS:]
    try:
        with open(PAIRS_PATH, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    except OSError:
        pass


def _read_pairs(limit: int = 40) -> list:
    try:
        with open(PAIRS_PATH, encoding="utf-8") as fh:
            lines = [ln for ln in fh.read().splitlines() if ln.strip()]
    except OSError:
        return []
    out = []
    for ln in lines[-limit:]:
        try:
            out.append(json.loads(ln))
        except ValueError:
            continue
    return out


def _heuristic_lessons(pairs: list) -> str:
    """Offline fallback — online brain dead to khud patterns nikaalo."""
    if not pairs:
        return ""
    openings, nums = set(), 0
    total = 0
    for p in pairs:
        c = (p.get("content") or "").strip()
        first = c.split(".")[0][:110]
        if first:
            openings.add(first)
        total += len(c)
        if any(ch.isdigit() for ch in c):
            nums += 1
    avg = total // max(len(pairs), 1)
    lessons = [
        f"- Winning outputs average {avg} chars — is range me likho.",
        f"- {nums}/{len(pairs)} winners me pakka number/name tha — pehli line me concrete detail.",
        "- Openings jo baar-baar pass hue: " + " | ".join(list(openings)[:4]),
        "- Structure: hook (concrete detail) → 1-2 body thoughts → takeaway. One idea per sentence.",
    ]
    return "\n".join(lessons)[:_MAX_DOC]


async def distill_lessons(force: bool = False) -> bool:
    """Online winners → online brain se techniques compress → lessons.md."""
    now = time.time()
    if not force and now - _state.get("last_distill", 0) < _DISTILL_GATE:
        return False
    pairs = _read_pairs()
    _state["last_distill"] = now
    _save_state()
    if not pairs:
        return False
    samples = "\n\n".join(
        f"[{i+1}] ({p.get('work','?')}): {p.get('content','')[:500]}"
        for i, p in enumerate(pairs[-12:])
    )
    import llm

    text = ""
    try:
        text = await llm.brain(
            "Ye ek automated earning system ki APPROVED winning outputs hain "
            "(final quality gate pass kar chuki). Inki COMMON techniques nikalo: "
            "kaise khulte hain, rhythm, length, kya cheez judges ko pass karwati hai. "
            "Sirf 8-10 numbered rules do, max 2400 chars, no praise no intro:\n\n"
            f"{samples[:7000]}",
            system="You compress writing patterns into transferable rules.",
        )
    except Exception:
        text = ""
    if not text or len(text.strip()) < 80:
        text = _heuristic_lessons(pairs)
    if not text:
        return False
    os.makedirs(KNOW_DIR, exist_ok=True)
    try:
        with open(LESSONS_PATH, "w", encoding="utf-8") as fh:
            fh.write(text.strip()[:_MAX_DOC])
    except OSError:
        return False
    import errorbox

    errorbox.record_event(
        "distill_lessons",
        "distill",
        f"{len(pairs)} gate-pass winners se lessons update ({len(text)} chars) — offline brains ko gyan transfer",
    )
    _cache["block"] = ""
    return True


async def tech_update(force: bool = False) -> bool:
    """Daily: web radar se aaj ka tech/AI brief — offline brain roz update hota hai."""
    now = time.time()
    if not force and now - _state.get("last_tech", 0) < _TECH_GATE:
        return False
    _state["last_tech"] = now
    _save_state()
    raw = ""
    try:
        from web_radar import fresh_context

        raw = await fresh_context(
            "latest AI model releases new technology breakthroughs this week",
            max_chars=1800,
        )
    except Exception:
        raw = ""
    if not raw:
        return False
    import llm

    text = ""
    try:
        text = await llm.brain(
            "Ye aaj ki tech/AI news hai. 6-8 bullet brief banao: kya naya aaya, "
            "smart models ab kya kar rahe, is earning-bot ke content/campaigns ke liye "
            "kya seekhne layak hai. Max 1800 chars, no fluff:\n\n" + raw[:3000],
            system="You write a terse daily tech briefing for an autonomous agent.",
        )
    except Exception:
        text = ""
    if not text or len(text.strip()) < 80:
        text = raw[:_MAX_DOC]
    os.makedirs(KNOW_DIR, exist_ok=True)
    try:
        with open(BRIEF_PATH, "w", encoding="utf-8") as fh:
            fh.write(text.strip()[:_MAX_DOC])
    except OSError:
        return False
    import errorbox

    errorbox.record_event(
        "tech_brief",
        "distill",
        f"daily tech brief update ({len(text)} chars) — offline brains aaj ke tech se aware",
    )
    _cache["block"] = ""
    return True


def knowledge_block(max_chars: int = 1200) -> str:
    """brain() me inject hone wala combined gyan block (lessons + tech brief)."""
    now = time.time()
    if _cache["block"] and now - _cache["block_ts"] < _BLOCK_TTL:
        return _cache["block"]
    parts = []
    lessons = ""
    try:
        with open(LESSONS_PATH, encoding="utf-8") as fh:
            lessons = fh.read().strip()
    except OSError:
        lessons = ""
    brief = ""
    try:
        with open(BRIEF_PATH, encoding="utf-8") as fh:
            brief = fh.read().strip()
    except OSError:
        brief = ""
    if lessons:
        parts.append("[DISTILLED LESSONS — gate-pass winners ki techniques, follow karo]\n" + lessons[:700])
    if brief:
        parts.append("[TECH BRIEF — aaj ki duniya, isi context me likho]\n" + brief[:400])
    block = "\n\n".join(parts)[:max_chars]
    _cache["block"] = block
    _cache["block_ts"] = now
    return block


async def tick() -> None:
    """main.py cycle se — 6h distill + 24h tech update (internal gates)."""
    st = _load_state()
    _state.update(st)
    try:
        await distill_lessons()
    except Exception:
        pass
    try:
        await tech_update()
    except Exception:
        pass

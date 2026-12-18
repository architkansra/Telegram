"""R286 SKILL EVOLVER — SkillOpt discipline hamare bot ke real data pe.

Microsoft SkillOpt (github.com/microsoft/SkillOpt) ka method, adapted:
  harvest (state ke real drafts + gate verdicts)
  → propose (bounded add/delete/replace edit by LLM)
  → VALIDATE (held-out examples pe old vs new skill ka blind A/B — judge LLM)
  → accept SIRF agar validation score strictly improve ho (held-out gate)
  → state/skills/<name>.md me likho (bot agle run me khud utha lega)

Zero model training — sirf skill text optimize hota hai. Kam se kam ek live
key chahiye: GEMINI_API_KEY > GROQ_API_KEY > OPENROUTER_API_KEY.
Run: python scripts/evolve_skills.py  (ya main.py cycle se daily auto)
"""

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(BASE, "state")
SKILLS_OUT = os.path.join(STATE, "skills")
EVOLVE_INTERVAL = 24 * 3600
MAX_SKILL_CHARS = 2400
_HELD_OUT: dict = {}

BACKENDS = (
    ("gemini", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions", "GEMINI_API_KEY", "gemini-2.0-flash"),
    ("groq", "https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY", "llama-3.3-70b-versatile"),
    ("openrouter", "https://openrouter.ai/api/v1/chat/completions", "OPENROUTER_API_KEY", "openai/gpt-4.1-mini"),
)
_OLLAMA_URL = "http://127.0.0.1:11434"


def _ollama_model() -> str:
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        import llm

        return llm._OLLAMA_LADDER[0]
    except Exception:
        return "qwen2.5:0.5b"


def _backend():
    import config

    for name, url, key_attr, model in BACKENDS:
        key = getattr(config, key_attr, "") or os.environ.get(key_attr, "")
        if key:
            return name, url, key, model
    # R289b: OFFLINE TRAINER — online keys sab dead to ollama local se hi skill evolve hota hai
    try:
        import httpx

        with httpx.Client(timeout=3) as client:
            client.get(f"{_OLLAMA_URL}/")
        return "ollama_local", _OLLAMA_URL, "", _ollama_model()
    except Exception:
        return None


async def _chat(url: str, key: str, model: str, messages: list, temperature: float = 0.4, max_tokens: int = 900) -> str:
    import httpx

    if url == _OLLAMA_URL:
        async with httpx.AsyncClient(timeout=180) as client:
            r = await client.post(
                f"{url}/api/chat",
                json={"model": model, "messages": messages, "stream": False,
                      "options": {"temperature": temperature, "num_predict": max_tokens}},
            )
            r.raise_for_status()
            return (r.json().get("message") or {}).get("content", "") or ""
    async with httpx.AsyncClient(timeout=90) as client:
        response = await client.post(
            url,
            headers={"Authorization": f"Bearer {key}"},
            json={"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens},
        )
        response.raise_for_status()
        return ((response.json().get("choices") or [{}])[0].get("message") or {}).get("content", "") or ""


def _harvest_examples(limit: int = 24) -> list:
    """Real drafts + gate verdicts state se: [(content, brief, approved: bool, issues: str)]."""
    import errorbox

    examples = []
    events = errorbox.load_events(400) if hasattr(errorbox, "load_events") else []
    for e in events:
        kind = str(e.get("type", ""))
        if kind in ("post_gate_remake", "gate_reject"):
            examples.append({"content": str(e.get("detail", ""))[:1200], "approved": False, "issues": str(e.get("detail", ""))[:300]})
        elif kind in ("posted", "post_hit", "schedule_posted"):
            examples.append({"content": str(e.get("detail", ""))[:1200], "approved": True, "issues": ""})
    return examples[-limit:]


def _holdout_split(examples: list) -> tuple:
    """SkillOpt held-out gate: 70% train signals, 30% validation (kabhi train me mix nahi)."""
    if len(examples) < 4:
        return examples, []
    cut = int(len(examples) * 0.7)
    return examples[:cut], examples[cut:]


async def _validate(url: str, key: str, model: str, skill_text: str, holdout: list) -> float:
    """Blind judge: skill ko diya, har holdout example pe batao skill ke rules pass hote hain ya nahi. Score = pass rate."""
    if not holdout:
        return 0.5
    passed = 0
    for ex in holdout:
        try:
            verdict = await _chat(
                url, key, model,
                [
                    {"role": "system", "content": f"Skill rules:\n{skill_text}\n\nJudge ONLY against these rules. Reply single word: PASS ya FAIL."},
                    {"role": "user", "content": f"Content:\n{ex['content'][:800]}"},
                ],
                temperature=0.0, max_tokens=8,
            )
            if "pass" in verdict.lower():
                passed += 1
        except Exception:
            continue
    return passed / len(holdout)


async def _propose_edit(url: str, key: str, model: str, skill_text: str, examples: list) -> str:
    good = [e["content"][:400] for e in examples if e["approved"]][:4]
    bad = [(e["content"][:400], e["issues"][:200]) for e in examples if not e["approved"]][:4]
    prompt = (
        "Ye ek agent ka SKILL document hai (uske output quality rules):\n\n"
        f"{skill_text}\n\n"
        "REAL data: pehle PASS hue outputs:\n" + "\n---\n".join(good or ["(koi nahi)"]) +
        "\n\nREJECT hue outputs (issues ke saath):\n" + "\n---\n".join(f"{c}\n[issue: {i}]" for c, i in bad or []) +
        "\n\nSkill me BOUNDED edit karo (SkillOpt discipline): sirf add/delete/replace — "
        "poora rewrite NAHI. Naye rules wo patterns pakde jo reject hone se bachate hain. "
        "Max 15 lines total rakho. Sirf naya skill document return karo, kuch aur nahi."
    )
    try:
        out = await _chat(url, key, model, [{"role": "user", "content": prompt}], temperature=0.3, max_tokens=700)
        out = out.strip().strip("`").removeprefix("markdown\n").strip()
        return out[:MAX_SKILL_CHARS] if 80 <= len(out) <= MAX_SKILL_CHARS else ""
    except Exception:
        return ""


async def evolve_skill(name: str, examples: list) -> dict:
    backend = _backend()
    if not backend:
        return {"skill": name, "result": "skip", "reason": "koi live API key nahi (GEMINI/GROQ/OPENROUTER)"}
    name_url, url, key, model = backend
    skill_loader = _load_module()
    current = skill_loader.load(name) or skill_loader.SEEDS.get(name, "")
    if not current or len(examples) < 4:
        return {"skill": name, "result": "skip", "reason": f"examples kam ({len(examples)})"}

    train, holdout = _holdout_split(examples)
    baseline = await _validate(url, key, model, current, holdout)
    candidate = await _propose_edit(url, key, model, current, train)
    if not candidate or candidate == current:
        return {"skill": name, "result": "no-edit", "baseline": round(baseline, 2)}

    improved = await _validate(url, key, model, candidate, holdout)
    if improved > baseline:
        os.makedirs(SKILLS_OUT, exist_ok=True)
        with open(os.path.join(SKILLS_OUT, f"{name}.md"), "w", encoding="utf-8") as handle:
            handle.write(candidate)
        _record(f"{name}_evolved", f"score {baseline:.2f} -> {improved:.2f} ({len(holdout)} held-out, backend {name_url})")
        return {"skill": name, "result": "EVOLVED", "baseline": round(baseline, 2), "improved": round(improved, 2)}
    _record(f"{name}_held", f"candidate {improved:.2f} <= baseline {baseline:.2f} — gate ne reject kiya (skill safe)")
    return {"skill": name, "result": "gate-rejected", "baseline": round(baseline, 2), "candidate": round(improved, 2)}


def _load_module():
    import skill_loader

    return skill_loader


def _record(kind: str, detail: str) -> None:
    try:
        import errorbox

        errorbox.record_event(kind, "skillopt", detail[:200])
    except Exception:
        pass


def _last_evolve() -> float:
    try:
        with open(os.path.join(STATE, "skills", "_last_evolve.json"), encoding="utf-8") as handle:
            return float(json.load(handle).get("ts", 0))
    except Exception:
        return 0.0


async def run(force: bool = False) -> list:
    import time

    if not force and time.time() - _last_evolve() < EVOLVE_INTERVAL:
        return [{"result": "skip", "reason": "24h gate"}]
    if not _backend():
        return [{"result": "skip", "reason": "koi live API key nahi"}]
    examples = _harvest_examples()
    results = []
    for name in ("content", "gate", "council", "radar", "sentinel"):
        try:
            results.append(await evolve_skill(name, examples))
        except Exception as exc:
            results.append({"skill": name, "result": "error", "reason": f"{type(exc).__name__}: {str(exc)[:100]}"})
    os.makedirs(SKILLS_OUT, exist_ok=True)
    with open(os.path.join(STATE, "skills", "_last_evolve.json"), "w", encoding="utf-8") as handle:
        json.dump({"ts": time.time()}, handle)
    return results


if __name__ == "__main__":
    print(json.dumps(asyncio.run(run(force="--force" in sys.argv)), indent=2))

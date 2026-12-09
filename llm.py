import json
import logging
import re
from datetime import datetime, timezone

import httpx

import config

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
BRAIN_BIG = "openai/gpt-oss-120b"
BRAIN_FAST = "openai/gpt-oss-20b"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
GEMINI_BIG = "gemini-3.8-flash"
NVIDIA_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
NIM_MODEL = "deepseek-ai/deepseek-v4.1-flash"
MAX_REVIEW_ROUNDS = 3
_gemini_dead: dict = {"date": "", "keys": set()}


def _gemini_keys() -> list[str]:
    keys = [k.strip() for k in config.GEMINI_API_KEY.split(",") if k.strip()]
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if _gemini_dead["date"] != today:
        _gemini_dead["date"] = today
        _gemini_dead["keys"].clear()
    return [k for k in keys if k not in _gemini_dead["keys"]]


def _content(payload: dict) -> str:
    msg = payload.get("choices", [{}])[0].get("message", {})
    text = msg.get("content") or ""
    if not text.strip():
        text = msg.get("reasoning") or ""
    return text.strip()


async def _gemini(prompt: str, system: str, temperature: float, max_tokens: int) -> str:
    keys = _gemini_keys()
    for key in keys:
        try:
            async with httpx.AsyncClient(timeout=90) as client:
                response = await client.post(
                    GEMINI_URL.format(model=GEMINI_BIG),
                    headers={"x-goog-api-key": key},
                    json={
                        "systemInstruction": {"parts": [{"text": system}]},
                        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                        "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens},
                    },
                )
            if response.status_code == 200:
                candidates = response.json().get("candidates", [])
                parts = candidates[0].get("content", {}).get("parts", []) if candidates else []
                return "".join(part.get("text", "") for part in parts).strip()
            if response.status_code in (429, 403):
                _gemini_dead["keys"].add(key)
                logging.warning("gemini key exhausted (%s), switching", response.status_code)
                continue
            logging.warning("gemini brain fail (%s): %s", response.status_code, response.text[:120])
            return ""
        except Exception as exc:
            logging.warning("gemini brain error: %s", exc)
            return ""
    return ""


async def _groq(model: str, messages: list, temperature: float, max_tokens: int) -> str:
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                GROQ_URL,
                headers={"Authorization": f"Bearer {config.GROQ_API_KEY}"},
                json={
                    "model": model,
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                    "reasoning_effort": "low",
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        logging.warning("groq brain %s fail (%s): %s", model, response.status_code, response.text[:120])
    except Exception as exc:
        logging.warning("groq brain error: %s", exc)
    return ""


async def _nim(model: str, messages: list, temperature: float, max_tokens: int) -> str:
    if not config.NVIDIA_API_KEY:
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                NVIDIA_URL,
                headers={"Authorization": f"Bearer {config.NVIDIA_API_KEY}"},
                json={
                    "model": model,
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        logging.warning("nim brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        logging.warning("nim brain error: %s", exc)
    return ""


async def brain(prompt: str, system: str = "", big: bool = False) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system_line = system or (
        "You are the AI brain of Saanchit Agents, an automated earning system. "
        f"Today is {today}. Write fresh, specific, non-repetitive content."
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": prompt},
    ]
    text = await _gemini(prompt, system_line, 0.8, 1600)
    if text:
        return text
    if config.GROQ_API_KEY:
        text = await _groq(BRAIN_BIG if big else BRAIN_FAST, messages, 0.8, 1600)
        if text:
            return text
    return await _nim(NIM_MODEL, messages, 0.8, 1600)


async def manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY:
        return True, "", False
    if not draft:
        return True, "", False
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the strict QA manager of an automated publishing system. "
        f"Today is {today}. Review the draft for: factual currency, quality, "
        "clarity, completeness and audience fit. "
        'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
        '"issues": ["specific issue", "..."]}'
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Latest research from our trend radar:\n{brief}\n"
    prompt += f"\nDraft to review:\n{draft[:3000]}"
    text = await _gemini(prompt, system, 0.3, 1200)
    if not text and config.GROQ_API_KEY:
        text = await _groq(
            BRAIN_BIG,
            [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            0.3,
            1200,
        )
    if not text:
        text = await _nim(
            NIM_MODEL,
            [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            0.3,
            1200,
        )
    if not text:
        return True, "", False
    text = re.sub(r"```(?:json)?", "", text)
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            data = json.loads(match.group(0))
        except ValueError:
            logging.warning("manager review bad-json: %s", text[:200])
            return True, "", False
        verdict = str(data.get("verdict", "approve")).lower()
        issues = data.get("issues", [])
        return verdict != "reject", "; ".join(str(i) for i in issues)[:500], True
    logging.warning("manager review no-json: %s", text[:200])
    return True, "", False


async def polish_until_approved(content: str, work_label: str, topic: str, big: bool) -> tuple[str, bool]:
    from radar import research_brief

    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY:
        return content, False
    if not content:
        return content, False
    brief = await research_brief()
    for _ in range(MAX_REVIEW_ROUNDS):
        ok, issues, healthy = await manager_review(content, work_label, brief)
        if not healthy:
            return content, False
        if ok:
            return content, True
        remake = await brain(
            f"Topic: {topic}\n"
            f"The QA manager rejected this draft with these issues: {issues}\n"
            f"Rewrite the complete draft fixing every issue:\n\n{content[:3000]}",
            system=(
                "You fix drafts based on QA manager feedback. "
                "Return the full corrected content in markdown."
            ),
            big=big,
        )
        if not remake:
            return content, False
        content = remake
    return content, False

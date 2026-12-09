import json
import logging
import re
from datetime import datetime, timezone

import httpx

import config

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
BRAIN_BIG = "openai/gpt-oss-120b"
BRAIN_FAST = "openai/gpt-oss-20b"
MAX_REVIEW_ROUNDS = 3


def _content(payload: dict) -> str:
    msg = payload.get("choices", [{}])[0].get("message", {})
    text = msg.get("content") or ""
    if not text.strip():
        text = msg.get("reasoning") or ""
    return text.strip()


async def brain(prompt: str, system: str = "", big: bool = False) -> str:
    if not config.GROQ_API_KEY:
        return ""
    model = BRAIN_BIG if big else BRAIN_FAST
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system_line = system or (
        "You are the AI brain of Saanchit Agents, an automated earning system. "
        f"Today is {today}. Write fresh, specific, non-repetitive content."
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": prompt},
    ]
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                GROQ_URL,
                headers={"Authorization": f"Bearer {config.GROQ_API_KEY}"},
                json={
                    "model": model,
                    "messages": messages,
                    "temperature": 0.8,
                    "max_tokens": 1600,
                    "reasoning_effort": "low",
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        logging.warning("groq brain %s fail (%s): %s", model, response.status_code, response.text[:120])
    except Exception as exc:
        logging.warning("groq brain error: %s", exc)
    return ""


async def manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY or not draft:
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
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                GROQ_URL,
                headers={"Authorization": f"Bearer {config.GROQ_API_KEY}"},
                json={
                    "model": BRAIN_BIG,
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": prompt},
                    ],
                    "temperature": 0.3,
                    "max_tokens": 1200,
                    "reasoning_effort": "low",
                },
            )
        if response.status_code == 200:
            text = _content(response.json())
            text = re.sub(r"```(?:json)?", "", text)
            match = re.search(r"\{.*\}", text, re.S)
            if match:
                data = json.loads(match.group(0))
                verdict = str(data.get("verdict", "approve")).lower()
                issues = data.get("issues", [])
                return verdict != "reject", "; ".join(str(i) for i in issues)[:500], True
            logging.warning("manager review no-json: %s", text[:200])
        else:
            logging.warning("manager review fail: %s %s", response.status_code, response.text[:120])
    except Exception as exc:
        logging.warning("manager review error: %s", exc)
    return True, "", False


async def polish_until_approved(content: str, work_label: str, topic: str, big: bool) -> tuple[str, bool]:
    from radar import research_brief

    if not config.GROQ_API_KEY or not content:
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

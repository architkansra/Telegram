import logging
from datetime import datetime, timezone

import httpx

import config

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
BRAIN_BIG = "llama-3.3-70b-versatile"
BRAIN_FAST = "llama-3.1-8b-instant"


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
                json={"model": model, "messages": messages, "temperature": 0.8, "max_tokens": 1600},
            )
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"].strip()
        logging.warning("groq brain %s fail (%s): %s", model, response.status_code, response.text[:120])
    except Exception as exc:
        logging.warning("groq brain error: %s", exc)
    return ""

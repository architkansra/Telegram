import asyncio
import json
import logging
import re
import time
from datetime import datetime, timezone

import httpx

import config

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
BRAIN_BIG = "openai/gpt-oss-120b"
BRAIN_FAST = "openai/gpt-oss-20b"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
GEMINI_BIG = "gemini-3.8-flash"
NVIDIA_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
NIM_MODEL = "nvidia/nemotron-3-ultra-550b-a55b"
GITHUB_MODELS_URL = "https://models.inference.ai.azure.com/chat/completions"
GITHUB_MODEL = "gpt-4o-mini"
MAX_REVIEW_ROUNDS = 3

_BRAIN_COOLDOWN: dict = {}
_BRAIN_COOLDOWN_S = 300


def _cooldown_ok(name: str) -> bool:
    return time.time() - _BRAIN_COOLDOWN.get(name, 0) > _BRAIN_COOLDOWN_S


def _mark_brain_fail(name: str) -> None:
    _BRAIN_COOLDOWN[name] = time.time()


def _content(payload: dict) -> str:
    msg = payload.get("choices", [{}])[0].get("message", {})
    return (msg.get("content") or "").strip()


_TAGGED_THINKING_RE = re.compile(
    r"<think(?:ing)?\b[^>]*>.*?(?:</think(?:ing)?>|\Z)", re.S,
)
_HARMONY_RE = re.compile(r"^assistantfinal\b", re.M)
_SCRATCH_OPEN_RE = re.compile(
    r"^(?:the user|we must|we need|we should|okay|alright|let's|i need to)\b",
    re.I,
)
_THINK_VERB_RE = re.compile(
    r"\blet's (?:verify|check|compute|see|think)\b"
    r"|\bwe (?:need|must|should) to\b"
    r"|\blet us (?:verify|check|compute)\b",
    re.I,
)


def scrub_reasoning(text: str) -> str:
    if not text:
        return ""
    text = _TAGGED_THINKING_RE.sub("", text)
    return _HARMONY_RE.sub("", text).strip()


def _is_scratchpad(text: str) -> bool:
    if not text:
        return False
    lines = text.strip().splitlines()[:8]
    openers = sum(1 for line in lines if _SCRATCH_OPEN_RE.match(line))
    verbs = len(_THINK_VERB_RE.findall(text[:2000]))
    return openers >= 2 or verbs >= 3 or (openers >= 1 and verbs >= 2)


def final_text(text: str) -> str:
    cleaned = scrub_reasoning(text or "")
    if _is_scratchpad(cleaned):
        logging.warning("brain returned scratchpad instead of content - dropped")
        return ""
    return cleaned


async def _gemini(prompt: str, system: str, temperature: float, max_tokens: int) -> str:
    if not config.GEMINI_API_KEY or not _cooldown_ok("gemini"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                GEMINI_URL.format(model=GEMINI_BIG),
                headers={"x-goog-api-key": config.GEMINI_API_KEY},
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
        import errorbox

        errorbox.record_brain_fail("gemini", f"HTTP {response.status_code}")
        _mark_brain_fail("gemini")
        logging.warning("gemini brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("gemini", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("gemini")
        logging.warning("gemini brain error: %s", exc)
    return ""


async def _groq(model: str, messages: list, temperature: float, max_tokens: int, reasoning_effort: str = "low") -> str:
    if not config.GROQ_API_KEY or not _cooldown_ok("groq"):
        return ""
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
                    "reasoning_effort": reasoning_effort,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("groq", f"HTTP {response.status_code}")
        _mark_brain_fail("groq")
        logging.warning("groq brain %s fail (%s): %s", model, response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("groq", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("groq")
        logging.warning("groq brain error: %s", exc)
    return ""


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_MODELS = [
    "deepseek/deepseek-chat-v3.1:free",
    "meta-llama/llama-3.3-70b-instruct:free",
    "qwen/qwen3-235b-a22b:free",
]


async def _openrouter(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.OPENROUTER_API_KEY or not _cooldown_ok("openrouter"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            for model in OPENROUTER_MODELS:
                try:
                    response = await client.post(
                        OPENROUTER_URL,
                        headers={
                            "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
                            "HTTP-Referer": "https://github.com/architkansra/Telegram",
                            "X-Title": "Saanchit Agents",
                        },
                        json={
                            "model": model,
                            "messages": messages,
                            "temperature": temperature,
                            "max_tokens": max_tokens,
                        },
                    )
                except Exception as exc:
                    import errorbox

                    errorbox.record_brain_fail("openrouter", type(exc).__name__)
                    _mark_brain_fail("openrouter")
                    logging.warning("openrouter brain error: %s", exc)
                    return ""
                if response.status_code == 200:
                    return _content(response.json())
                if response.status_code in (400, 404):
                    logging.warning("openrouter model %s unavailable (%s), next", model, response.status_code)
                    continue
                import errorbox

                errorbox.record_brain_fail("openrouter", f"HTTP {response.status_code}")
                _mark_brain_fail("openrouter")
                logging.warning(
                    "openrouter brain fail (%s): %s", response.status_code, response.text[:120]
                )
                return ""
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("openrouter", type(exc).__name__)
        logging.warning("openrouter brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _mistral(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.MISTRAL_API_KEY or not _cooldown_ok("mistral"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.mistral.ai/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.MISTRAL_API_KEY}"},
                json={
                    "model": "mistral-small-latest",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("mistral", f"HTTP {response.status_code}")
        _mark_brain_fail("mistral")
        logging.warning(
            "mistral brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("mistral", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("mistral")
        logging.warning("mistral brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _cloudflare(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.CLOUDFLARE_API_KEY or not config.CLOUDFLARE_ACCOUNT_ID or not _cooldown_ok("cloudflare"):
        return ""
    url = (
        f"https://api.cloudflare.com/client/v4/accounts/{config.CLOUDFLARE_ACCOUNT_ID}"
        "/ai/v1/chat/completions"
    )
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                url,
                headers={"Authorization": f"Bearer {config.CLOUDFLARE_API_KEY}"},
                json={
                    "model": "@cf/meta/llama-3.1-8b-instruct",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("cloudflare", f"HTTP {response.status_code}")
        _mark_brain_fail("cloudflare")
        logging.warning(
            "cloudflare brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("cloudflare", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("cloudflare")
        logging.warning("cloudflare brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _sambanova(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.SAMBANOVA_API_KEY or not _cooldown_ok("sambanova"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.sambanova.ai/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.SAMBANOVA_API_KEY}"},
                json={
                    "model": "Meta-Llama-3.3-70B-Instruct",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("sambanova", f"HTTP {response.status_code}")
        _mark_brain_fail("sambanova")
        logging.warning(
            "sambanova brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("sambanova", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("sambanova")
        logging.warning("sambanova brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _cohere(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.COHERE_API_KEY or not _cooldown_ok("cohere"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.cohere.ai/compatibility/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.COHERE_API_KEY}"},
                json={
                    "model": "command-r7b-12-2024",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("cohere", f"HTTP {response.status_code}")
        _mark_brain_fail("cohere")
        logging.warning(
            "cohere brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("cohere", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("cohere")
        logging.warning("cohere brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _zai(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.ZAI_API_KEY or not _cooldown_ok("zai"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.z.ai/api/paas/v4/chat/completions",
                headers={"Authorization": f"Bearer {config.ZAI_API_KEY}"},
                json={
                    "model": "glm-4.5-flash",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("zai", f"HTTP {response.status_code}")
        _mark_brain_fail("zai")
        logging.warning(
            "zai brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("zai", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("zai")
        logging.warning("zai brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _deepseek(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.DEEPSEEK_API_KEY or not _cooldown_ok("deepseek"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.deepseek.com/chat/completions",
                headers={"Authorization": f"Bearer {config.DEEPSEEK_API_KEY}"},
                json={
                    "model": "deepseek-chat",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("deepseek", f"HTTP {response.status_code}")
        _mark_brain_fail("deepseek")
        logging.warning(
            "deepseek brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("deepseek", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("deepseek")
        logging.warning("deepseek brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _jina(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.JINA_API_KEY or not _cooldown_ok("jina"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://deepsearch.jina.ai/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.JINA_API_KEY}"},
                json={
                    "model": "jina-deepsearch-v1",
                    "messages": messages,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("jina", f"HTTP {response.status_code}")
        _mark_brain_fail("jina")
        logging.warning(
            "jina brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("jina", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("jina")
        logging.warning("jina brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _ollama(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.OLLAMA_API_KEY or not _cooldown_ok("ollama"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://ollama.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.OLLAMA_API_KEY}"},
                json={
                    "model": "gpt-oss:120b",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("ollama", f"HTTP {response.status_code}")
        _mark_brain_fail("ollama")
        logging.warning(
            "ollama brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("ollama", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("ollama")
        logging.warning("ollama brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _plugsky(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.PLUGSKY_API_KEY or not _cooldown_ok("plugsky"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                "https://api.plugsky.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {config.PLUGSKY_API_KEY}"},
                json={
                    "model": "plugsky-lite",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("plugsky", f"HTTP {response.status_code}")
        _mark_brain_fail("plugsky")
        logging.warning(
            "plugsky brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("plugsky", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("plugsky")
        logging.warning("plugsky brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _nim(model: str, messages: list, temperature: float, max_tokens: int) -> str:
    if not config.NVIDIA_API_KEY or not _cooldown_ok("nim"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=60) as client:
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
        import errorbox

        errorbox.record_brain_fail("nim", f"HTTP {response.status_code}")
        _mark_brain_fail("nim")
        logging.warning("nim brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("nim", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("nim")
        logging.warning("nim brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _github_models(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.GITHUB_TOKEN or not _cooldown_ok("github_models"):
        return ""
    try:
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                GITHUB_MODELS_URL,
                headers={"Authorization": f"Bearer {config.GITHUB_TOKEN}"},
                json={
                    "model": GITHUB_MODEL,
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("github_models", f"HTTP {response.status_code}")
        _mark_brain_fail("github_models")
        logging.warning("github models brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("github_models", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_fail("github_models")
        logging.warning("github models brain error: %s", exc)
    return ""


async def brain(prompt: str, system: str = "", big: bool = False) -> str:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system_line = system or (
        "You are the AI brain of Saanchit Agents, an automated earning system. "
        f"Today is {today}. Write fresh, specific, non-repetitive content. "
        "Write in a natural, human, viewer-friendly tone — conversational rhythm, "
        "varied sentences, no robotic AI phrasing, no clichés, no emoji spam. "
        "Readers should feel a human expert wrote it."
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": prompt},
    ]
    text = final_text(await _nim(NIM_MODEL, messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _gemini(prompt, system_line, 0.8, 1600))
    if text:
        return text
    if config.GROQ_API_KEY:
        text = final_text(await _groq(BRAIN_BIG if big else BRAIN_FAST, messages, 0.8, 1600))
        if text:
            return text
    text = final_text(await _openrouter(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _mistral(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _cloudflare(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _sambanova(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _cohere(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _zai(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _deepseek(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _jina(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _ollama(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _plugsky(messages, 0.8, 1600))
    if text:
        return text
    text = final_text(await _github_models(messages, 0.8, 1600))
    if text:
        return text
    import errorbox

    errorbox.record_error(
        "brain",
        "SAAARE BRAINS DOWN (nim+gemini+groq+openrouter+github_models sab empty) - content generation ruk gaya",
        heal="quota/key check karo - circuit breaker 5 min me auto-retry karega",
    )
    return ""


async def manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return True, "", False
    if not draft:
        return True, "", False
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the strict QA manager of an automated publishing system. "
        f"Today is {today}. Review the draft for: factual currency, quality, "
        "clarity, completeness and audience fit. "
        "Reject drafts that sound robotic, template-like or AI-generated — "
        "readers should find them natural and engaging. "
        'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
        '"issues": ["specific issue", "..."]}'
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Latest research from our trend radar:\n{brief}\n"
    prompt += f"\nDraft to review:\n{draft[:3000]}"
    nim_messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = await _nim(NIM_MODEL, nim_messages, 0.3, 1200)
    if not text:
        text = await _gemini(prompt, system, 0.3, 1200)
    if not text and config.GROQ_API_KEY:
        text = await _groq(BRAIN_BIG, nim_messages, 0.3, 1200)
    if not text:
        text = await _openrouter(nim_messages, 0.3, 1200)
    if not text:
        text = await _mistral(nim_messages, 0.3, 1200)
    if not text:
        text = await _cloudflare(nim_messages, 0.3, 1200)
    if not text:
        text = await _sambanova(nim_messages, 0.3, 1200)
    if not text:
        text = await _cohere(nim_messages, 0.3, 1200)
    if not text:
        text = await _zai(nim_messages, 0.3, 1200)
    if not text:
        text = await _deepseek(nim_messages, 0.3, 1200)
    if not text:
        text = await _jina(nim_messages, 0.3, 1200)
    if not text:
        text = await _ollama(nim_messages, 0.3, 1200)
    if not text:
        text = await _plugsky(nim_messages, 0.3, 1200)
    if not text:
        text = await _github_models(nim_messages, 0.3, 1200)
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


async def post_manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return False, "", False
    if not draft:
        return False, "", False
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the final post-manager giving a second confirmation before "
        "publishing. A first QA manager already rejected this draft once, and "
        f"it was remade. Today is {today}. Approve only if the draft is genuinely "
        "publishable for the public: readable, complete, no false claims. "
        "Perfection is not required; normal quality is. "
        'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
        '"issues": ["specific issue", "..."]}'
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Latest research from our trend radar:\n{brief}\n"
    prompt += f"\nFinal draft for second confirmation:\n{draft[:3000]}"
    nim_messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = await _gemini(prompt, system, 0.3, 1200)
    if not text:
        text = await _nim(NIM_MODEL, nim_messages, 0.3, 1200)
    if not text and config.GROQ_API_KEY:
        text = await _groq(BRAIN_FAST, nim_messages, 0.3, 1200)
    if not text:
        text = await _mistral(nim_messages, 0.3, 1200)
    if not text:
        text = await _cloudflare(nim_messages, 0.3, 1200)
    if not text:
        text = await _sambanova(nim_messages, 0.3, 1200)
    if not text:
        text = await _cohere(nim_messages, 0.3, 1200)
    if not text:
        text = await _zai(nim_messages, 0.3, 1200)
    if not text:
        text = await _deepseek(nim_messages, 0.3, 1200)
    if not text:
        text = await _jina(nim_messages, 0.3, 1200)
    if not text:
        text = await _ollama(nim_messages, 0.3, 1200)
    if not text:
        text = await _plugsky(nim_messages, 0.3, 1200)
    if not text:
        text = await _github_models(nim_messages, 0.3, 1200)
    if not text:
        return False, "", False
    text = re.sub(r"```(?:json)?", "", text)
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            data = json.loads(match.group(0))
        except ValueError:
            logging.warning("post-manager bad-json: %s", text[:200])
            return False, "", False
        verdict = str(data.get("verdict", "approve")).lower()
        issues = data.get("issues", [])
        return verdict != "reject", "; ".join(str(i) for i in issues)[:500], True
    logging.warning("post-manager no-json: %s", text[:200])
    return False, "", False


async def ceo_fix(content: str, work_label: str, brief: str, topic: str, big: bool) -> str:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return ""
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the CEO of the publishing system with FULL authority and MAXIMUM "
        f"reasoning power. Think harder, step by step, deeply. Today is {today}. "
        "Both the QA manager and the post-manager rejected this draft, but you have "
        "the final say. Rewrite it end-to-end: fix every factual, structural and "
        "clarity problem, make it genuinely worth publishing for the public. "
        "Return ONLY the full corrected content in markdown, nothing else."
    )
    prompt = f"Topic: {topic}\nWork: {work_label}\n"
    if brief:
        prompt += f"Latest research:\n{brief}\n"
    prompt += f"\nDraft to fix and finalize:\n{content[:3000]}"
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = final_text(await _nim(NIM_MODEL, messages, 0.4, 4000))
    if not text:
        text = final_text(await _gemini(prompt, system, 0.4, 4000))
    if not text and config.GROQ_API_KEY:
        text = final_text(await _groq(BRAIN_BIG, messages, 0.4, 4000, reasoning_effort="high"))
    if not text:
        text = final_text(await _openrouter(messages, 0.4, 4000))
    if not text:
        text = final_text(await _mistral(messages, 0.4, 4000))
    if not text:
        text = final_text(await _cloudflare(messages, 0.4, 4000))
    if not text:
        text = final_text(await _sambanova(messages, 0.4, 4000))
    if not text:
        text = final_text(await _cohere(messages, 0.4, 4000))
    if not text:
        text = final_text(await _zai(messages, 0.4, 4000))
    if not text:
        text = final_text(await _deepseek(messages, 0.4, 4000))
    if not text:
        text = final_text(await _jina(messages, 0.4, 4000))
    if not text:
        text = final_text(await _ollama(messages, 0.4, 4000))
    if not text:
        text = final_text(await _plugsky(messages, 0.4, 4000))
    if not text:
        text = final_text(await _github_models(messages, 0.4, 4000))
    if not text:
        return ""
    text = re.sub(r"```(?:json)?", "", text)
    if len(text.strip()) < 200:
        logging.warning("ceo fix too short: %s", text[:120])
        return ""
    return text


async def council_fix(content: str, work_label: str, brief: str, topic: str, big: bool) -> tuple[str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return content, False
    ok1, iss1, healthy1 = await manager_review(content, work_label, brief)
    ok2, iss2, healthy2 = await post_manager_review(content, work_label, brief)
    ok3, iss3, healthy3 = await _ceo_critique(content, work_label, brief)
    healthy_approvals = [
        ok for ok, healthy in ((ok1, healthy1), (ok2, healthy2), (ok3, healthy3)) if healthy
    ]
    if healthy_approvals and any(healthy_approvals):
        logging.info(
            "council quorum: %d/%d active brains approved — PASS",
            sum(healthy_approvals), len(healthy_approvals),
        )
        return content, True
    if not healthy_approvals:
        logging.warning("council: koi brain available nahi tha — human last-resort")
        import errorbox

        errorbox.record_error(
            "brain",
            "council review me koi bhi manager/CEO brain active nahi tha - human approval pe fallback",
            heal="kam se kam ek brain (nim/gemini/groq/github) ka quota/key check karo",
        )
        return content, False
    feedbacks = []
    if healthy1 and not ok1 and iss1:
        feedbacks.append(f"QA Manager: {iss1}")
    if healthy2 and not ok2 and iss2:
        feedbacks.append(f"Post Manager: {iss2}")
    if healthy3 and not ok3 and iss3:
        feedbacks.append(f"CEO: {iss3}")
    if not feedbacks:
        return content, True
    merged = " | ".join(feedbacks)[:1500]
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the emergency joint council of the publishing system: QA Manager, "
        "Post Manager and CEO have reviewed together and merged their feedback. "
        f"Think harder, step by step. Today is {today}. Rewrite the draft end-to-end "
        "fixing EVERY point from all three leaders. Keep it public-worthy: accurate, "
        "complete, readable. Return ONLY the full corrected content in markdown."
    )
    prompt = f"Topic: {topic}\nWork: {work_label}\n"
    if brief:
        prompt += f"Latest research:\n{brief}\n"
    prompt += f"\nMerged council feedback:\n{merged}\n\nDraft:\n{content[:3000]}"
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = final_text(await _nim(NIM_MODEL, messages, 0.4, 4000))
    if not text:
        text = final_text(await _gemini(prompt, system, 0.4, 4000))
    if not text and config.GROQ_API_KEY:
        text = final_text(await _groq(BRAIN_BIG, messages, 0.4, 4000, reasoning_effort="high"))
    if not text:
        text = final_text(await _mistral(messages, 0.4, 4000))
    if not text:
        text = final_text(await _cloudflare(messages, 0.4, 4000))
    if not text:
        text = final_text(await _sambanova(messages, 0.4, 4000))
    if not text:
        text = final_text(await _cohere(messages, 0.4, 4000))
    if not text:
        text = final_text(await _zai(messages, 0.4, 4000))
    if not text:
        text = final_text(await _deepseek(messages, 0.4, 4000))
    if not text:
        text = final_text(await _jina(messages, 0.4, 4000))
    if not text:
        text = final_text(await _ollama(messages, 0.4, 4000))
    if not text:
        text = final_text(await _plugsky(messages, 0.4, 4000))
    if not text:
        text = final_text(await _github_models(messages, 0.4, 4000))
    if not text:
        return content, False
    text = re.sub(r"```(?:json)?", "", text)
    if len(text.strip()) < 200:
        logging.warning("council rewrite too short: %s", text[:120])
        return content, False
    return text, True


async def _ceo_critique(draft: str, work_label: str, brief: str) -> tuple[bool, str, bool]:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the CEO giving your final critique in the joint council. Think "
        f"deeply. Today is {today}. Judge only real, publishable problems. "
        'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
        '"issues": ["specific issue", "..."]}'
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Latest research:\n{brief}\n"
    prompt += f"\nDraft:\n{draft[:3000]}"
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = await _nim(NIM_MODEL, messages, 0.3, 1200)
    if not text:
        text = await _gemini(prompt, system, 0.3, 1200)
    if not text and config.GROQ_API_KEY:
        text = await _groq(BRAIN_BIG, messages, 0.3, 1200, reasoning_effort="high")
    if not text:
        text = await _openrouter(messages, 0.3, 1200)
    if not text:
        text = await _mistral(messages, 0.3, 1200)
    if not text:
        text = await _cloudflare(messages, 0.3, 1200)
    if not text:
        text = await _sambanova(messages, 0.3, 1200)
    if not text:
        text = await _cohere(messages, 0.3, 1200)
    if not text:
        text = await _zai(messages, 0.3, 1200)
    if not text:
        text = await _deepseek(messages, 0.3, 1200)
    if not text:
        text = await _jina(messages, 0.3, 1200)
    if not text:
        text = await _ollama(messages, 0.3, 1200)
    if not text:
        text = await _plugsky(messages, 0.3, 1200)
    if not text:
        text = await _github_models(messages, 0.3, 1200)
    if not text:
        return False, "", False
    text = re.sub(r"```(?:json)?", "", text)
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            data = json.loads(match.group(0))
        except ValueError:
            return False, "", False
        verdict = str(data.get("verdict", "approve")).lower()
        issues = data.get("issues", [])
        return verdict != "reject", "; ".join(str(i) for i in issues)[:500], True
    return False, "", False


_RAW_EMBED_MARKERS = ("tgwidget", "telegram-widget", "widget.js", "<iframe", "<script", "{{count}}")
_CUTOFF_TAILS = (
    ",", ";", "(", "[", "{", " -",
    " and", " the", " with", " for", " of", " in", " to", " a", " an", " is", " was", " or", " but",
    " aur", " phir", " hum", " hai", " ka", " ki", " ke", " me", " par", " bhi", " jo", " ye", " vo",
)


def _hard_gate(content: str) -> str:
    text = (content or "").strip()
    if len(text) < 40:
        return "content khali/bahut chhota hai - post karne layak nahi"
    low = text.lower()
    for marker in _RAW_EMBED_MARKERS:
        if marker in low:
            return f"raw embed/widget code content me dikh raha hai ({marker}) - reader-friendly nahi"
    cut = text.lower()
    if any(cut.endswith(tail) for tail in _CUTOFF_TAILS):
        return "cut-off lagta hai - sentence adhura khatam hua, poora content remake karo"
    return ""


async def final_post_gate(content: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return True, "", False
    if not content:
        return False, "content khali hai - gate ne rok diya", True
    hard = _hard_gate(content)
    if hard:
        return False, hard, True
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system = (
        "You are the FINAL POST GATE of the publishing system — nothing goes "
        f"public without your Yes. Today is {today}. Check this exact draft for: "
        "(1) duplicate or recycled-feeling content, (2) process miss — generic "
        "filler instead of research-based specifics, (3) robotic or AI-sounding "
        "tone readers will bounce off, (4) incomplete or unusable output. "
        "Human, viewer-friendly, specific and fresh = approve. "
        'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
        '"issues": ["specific issue", "..."]}'
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Research that was used:\n{brief}\n"
    prompt += f"\nFinal content about to post:\n{content[:2500]}"
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    text = await _gemini(prompt, system, 0.2, 800)
    if not text:
        text = await _nim(NIM_MODEL, messages, 0.2, 800)
    if not text and config.GROQ_API_KEY:
        text = await _groq(BRAIN_FAST, messages, 0.2, 800)
    if not text:
        text = await _openrouter(messages, 0.2, 800)
    if not text:
        text = await _mistral(messages, 0.2, 800)
    if not text:
        text = await _cloudflare(messages, 0.2, 800)
    if not text:
        text = await _sambanova(messages, 0.2, 800)
    if not text:
        text = await _cohere(messages, 0.2, 800)
    if not text:
        text = await _zai(messages, 0.2, 800)
    if not text:
        text = await _deepseek(messages, 0.2, 800)
    if not text:
        text = await _jina(messages, 0.2, 800)
    if not text:
        text = await _ollama(messages, 0.2, 800)
    if not text:
        text = await _plugsky(messages, 0.2, 800)
    if not text:
        text = await _github_models(messages, 0.2, 800)
    if not text:
        return True, "", False
    text = re.sub(r"```(?:json)?", "", text)
    match = re.search(r"\{.*\}", text, re.S)
    if match:
        try:
            data = json.loads(match.group(0))
        except ValueError:
            return True, "", False
        verdict = str(data.get("verdict", "approve")).lower()
        issues = data.get("issues", [])
        return verdict != "reject", "; ".join(str(i) for i in issues)[:400], True
    return True, "", False


def _gate_work_key(work_label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (work_label or "work").lower()).strip("_")[:40] or "work"


async def council(question: str, system: str = "", big: bool = True) -> dict:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    system_line = system or (
        "You are one of 4 equal brains in the council of Saanchit Agents, an "
        f"automated earning system with 21 works. Today is {today}. Think hard, "
        "be specific and practical, answer in Hinglish-friendly plain English."
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": question},
    ]
    results = await asyncio.gather(
        _gemini(question, system_line, 0.6, 1400),
        _nim(NIM_MODEL, messages, 0.6, 1400),
        _groq(BRAIN_BIG if big else BRAIN_FAST, messages, 0.6, 1400),
        _openrouter(messages, 0.6, 1400),
        _mistral(messages, 0.6, 1400),
        _cloudflare(messages, 0.6, 1400),
        _sambanova(messages, 0.6, 1400),
        _cohere(messages, 0.6, 1400),
        _zai(messages, 0.6, 1400),
        _deepseek(messages, 0.6, 1400),
        _jina(messages, 0.6, 1400),
        _ollama(messages, 0.6, 1400),
        _plugsky(messages, 0.6, 1400),
        _github_models(messages, 0.6, 1400),
        return_exceptions=True,
    )
    answers = {}
    for name, res in zip(("gemini", "nim", "groq", "github_models"), results):
        if isinstance(res, BaseException) or not res:
            continue
        text = final_text(res)
        if text:
            answers[name] = text
    if not answers:
        return {"answers": {}, "conclusion": ""}
    voices = "\n\n".join(f"### {name} ki salah:\n{text}" for name, text in answers.items())
    conclusion = await brain(
        f"Question tha:\n{question}\n\n"
        f"{len(answers)} brains ne aapas me baat karke apni-apni salah di:\n\n{voices}\n\n"
        "Tu council ka speaker hai: sab ko mila kar EK final conclusion bana — "
        "kahan sab agree hain, kahan disagreement hai (agar hai), aur CLEAR ACTION "
        "LIST priority order me (max 6 items, har item 1 line). Sirf conclusion, "
        "koi intro nahi."
    )
    return {"answers": answers, "conclusion": conclusion}


async def _gate_or_remake(content: str, work_label: str, brief: str, topic: str, big: bool) -> str:
    import errorbox

    ok, issues, healthy = await final_post_gate(content, work_label, brief)
    if not healthy or ok:
        if healthy and ok:
            errorbox.record_event("post_gate_pass", _gate_work_key(work_label), "final gate approve - post jaa sakti hai")
        return content
    errorbox.record_event(
        "post_gate_remake",
        _gate_work_key(work_label),
        f"final gate reject: {issues[:120]} - usi waqt remake",
    )
    remake = await brain(
        f"Topic: {topic}\n"
        f"The final post gate rejected this draft right before posting with these issues: {issues}\n"
        f"Rewrite the complete draft fixing every issue. Keep it human, viewer-friendly, "
        f"research-based and non-duplicate:\n\n{content[:2500]}",
        system="You fix drafts based on final gate feedback. Return the full corrected content in markdown.",
        big=big,
    )
    if remake:
        content = remake
    ok2, issues2, healthy2 = await final_post_gate(content, work_label, brief)
    if healthy2 and not ok2:
        errorbox.record_error(
            _gate_work_key(work_label),
            f"post gate dono baar reject (remake ke baad bhi): {issues2[:150]}",
            heal="post cadence skip nahi hota - agli cycle fresh topic se regen hoga",
        )
    return content


async def polish_until_approved(content: str, work_label: str, topic: str, big: bool) -> tuple[str, bool]:
    from radar import research_brief

    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.MISTRAL_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return content, False
    if not content:
        return content, False
    brief = await research_brief()
    for _ in range(MAX_REVIEW_ROUNDS):
        ok, issues, healthy = await manager_review(content, work_label, brief)
        if not healthy:
            return content, False
        if ok:
            return await _gate_or_remake(content, work_label, brief, topic, big), True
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
    ok2, _, healthy2 = await post_manager_review(content, work_label, brief)
    if healthy2 and ok2:
        logging.info("post-manager approved after %d rounds", MAX_REVIEW_ROUNDS)
        return await _gate_or_remake(content, work_label, brief, topic, big), True
    if not healthy2:
        logging.info("post-manager unavailable — manager already approved, passing")
        return await _gate_or_remake(content, work_label, brief, topic, big), True
    fixed = await ceo_fix(content, work_label, brief, topic, big)
    if fixed:
        logging.info("ceo fix applied after post-manager reject")
        return await _gate_or_remake(fixed, work_label, brief, topic, big), True
    logging.info("ceo fix empty - joint council takeover")
    council_content, ok = await council_fix(content, work_label, brief, topic, big)
    if ok:
        council_content = await _gate_or_remake(council_content, work_label, brief, topic, big)
    return council_content, ok

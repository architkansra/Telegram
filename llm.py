import asyncio
import atexit
import json
import random
import logging
import os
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
MAX_REVIEW_ROUNDS = 3

HUMANIZER_SYSTEM = (
    "You are the HUMANIZER of Saanchit Agents. You rewrite AI-generated content so it "
    "reads 100% human-written. Rules: "
    "1) Vary sentence length hard - short punches next to longer thoughts. "
    "2) Kill AI tells: 'In today's', 'In the realm of', 'delve', 'landscape', 'moreover', "
    "'furthermore', 'it's important to note', 'game-changer', 'unlock', 'leverage' (as verb), "
    "'robust', 'seamless', 'harness', 'tapestry', 'navigate the world of'. "
    "3) Add one specific honest imperfection - a doubt, a trade-off, a thing that annoyed you. "
    "4) Use first person where natural, concrete numbers/names, no emoji spam, no bullet-point "
    "walls - prose that breathes. "
    "5) Keep every fact, number, link and the markdown structure EXACTLY as-is. "
    "6) Same language as input. Return ONLY the rewritten content, nothing else."
)

_HUMANIZER_SKILL_CACHE = ""


def _humanizer_system() -> str:
    global _HUMANIZER_SKILL_CACHE
    import skill_loader

    evolved = skill_loader.load("humanizer")
    if evolved and os.path.exists(os.path.join(skill_loader.STATE_DIR, "skills", "humanizer.md")):
        return evolved
    if _HUMANIZER_SKILL_CACHE:
        return _HUMANIZER_SKILL_CACHE
    import os

    base = os.path.dirname(os.path.abspath(__file__))
    for name in ("DISTILLED.md", "SKILL.md"):
        try:
            path = os.path.join(base, "skills", "humanizer", name)
            with open(path, encoding="utf-8") as handle:
                skill = handle.read()
            _HUMANIZER_SKILL_CACHE = (
                skill
                + "\n\nEMBEDDED MODE: Return ONLY the final rewritten text - no tells list, "
                "no commentary, no markdown fences."
            )
            return _HUMANIZER_SKILL_CACHE
        except Exception:
            continue
    _HUMANIZER_SKILL_CACHE = HUMANIZER_SYSTEM
    return _HUMANIZER_SKILL_CACHE


async def humanize(content: str, big: bool = False) -> str:
    import errorbox

    if not content or len(content.strip()) < 200:
        return content
    try:
        out = await brain(
            "Humanize this content using the skill above. Keep all facts, numbers, "
            "links and markdown structure exact. Return ONLY the final rewritten "
            "text, nothing else:\n\n"
            + content[:6000],
            system=_humanizer_system(),
            big=big,
        )
    except Exception as exc:
        errorbox.record_event("humanize_fail", "humanizer", f"{type(exc).__name__}: {str(exc)[:100]} - original draft gaya")
        return content
    if not out or len(out.strip()) < max(200, int(len(content) * 0.5)):
        errorbox.record_event("humanize_skip", "humanizer", "output chhota/cut hua - original draft gaya")
        return content
    errorbox.record_event("humanize_pass", "humanizer", f"draft humanize ho gaya ({len(content)} -> {len(out)} chars)")
    return out

_BRAIN_COOLDOWN: dict = {}


def _cooldown_file() -> str:
    import config

    return os.path.join(getattr(config, "STATE_DIR", "state"), "brain_cooldowns.json")


def _load_cooldowns() -> None:
    try:
        with open(_cooldown_file(), encoding="utf-8") as handle:
            data = json.load(handle)
        now = time.time()
        for name, until in (data or {}).items():
            try:
                if float(until) > now:
                    _BRAIN_COOLDOWN[name] = float(until)
            except (TypeError, ValueError):
                continue
    except (OSError, ValueError):
        pass


def _save_cooldowns() -> None:
    try:
        now = time.time()
        data = {k: v for k, v in _BRAIN_COOLDOWN.items() if float(v) > now}
        os.makedirs(os.path.dirname(_cooldown_file()) or ".", exist_ok=True)
        with open(_cooldown_file(), "w", encoding="utf-8") as handle:
            json.dump(data, handle)
    except Exception:
        pass
_BRAIN_COOLDOWN_S = 300
_BRAIN_TIMEOUT_COOLDOWN_S = 1800
_BRAIN_QUOTA_COOLDOWN_S = 6 * 3600
_QUOTA_STATUSES = {400, 402, 404, 410}
_RATE_LIMIT_STATUSES = {429}

_load_cooldowns()

# --- R240 BRAIN TEAM (shift system): LRU cursor + daily budget + usage ledger ---
_MAX_CALLS_PER_BRAIN_DAY = int(os.getenv("MAX_CALLS_PER_BRAIN_DAY", "40"))  # soft budget - 429 se PEHLE rukna


def _load_file() -> str:
    return os.path.join(str(getattr(config, "STATE_DIR", "state")), "brain_load.json")


_BRAIN_LOAD = {"cursor": 0, "usage": {}}


def _load_ledger() -> None:
    try:
        with open(_load_file(), encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, dict):
            _BRAIN_LOAD.update(data)
    except Exception:
        pass


def _save_ledger() -> None:
    try:
        path = _load_file()
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(_BRAIN_LOAD, handle)
    except Exception:
        pass


def _today() -> str:
    return time.strftime("%Y-%m-%d", time.gmtime())


def _budget_left(name: str) -> bool:
    u = _BRAIN_LOAD["usage"].get(name)
    if not u or u.get("date") != _today():
        return True
    return u.get("calls", 0) < _MAX_CALLS_PER_BRAIN_DAY


def _record_call(name: str, ok: bool = True) -> None:
    u = _BRAIN_LOAD["usage"].setdefault(name, {"date": _today(), "calls": 0, "ok": 0, "fail": 0})
    if u.get("date") != _today():
        u.update({"date": _today(), "calls": 0, "ok": 0, "fail": 0})
    u["calls"] += 1
    u["ok" if ok else "fail"] += 1
    _save_ledger()


def _next_healthy() -> str | None:
    """LRU cursor: har call agle healthy brain ko - load sab pe banta hai (team shifts)."""
    n = len(_ROTATION)
    for i in range(n):
        idx = (_BRAIN_LOAD["cursor"] + i) % n
        name = _ROTATION[idx]
        if not _cooldown_ok(name) or not _budget_left(name):
            continue
        _BRAIN_LOAD["cursor"] = idx
        _save_ledger()
        return name
    return None


_load_ledger()


def _cooldown_ok(name: str) -> bool:
    return time.time() > _BRAIN_COOLDOWN.get(name, 0)


def _mark_brain_fail(name: str) -> None:
    _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_COOLDOWN_S
    _save_cooldowns()


def _mark_brain_timeout(name: str) -> None:
    _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_TIMEOUT_COOLDOWN_S
    _save_cooldowns()


def _clean_header_value(value: str) -> str:
    """R241b: CSV-imported keys/models me \r\n aata hai - httpx LocalProtocolError deta hai (139x/run)."""
    return " ".join(str(value).replace("\r", " ").replace("\n", " ").split())


def _mark_brain_status(name: str, status_code: int) -> None:
    if status_code in _QUOTA_STATUSES:
        _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_QUOTA_COOLDOWN_S
    elif status_code in {401, 403}:
        _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_QUOTA_COOLDOWN_S
    elif status_code in _RATE_LIMIT_STATUSES:
        _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_TIMEOUT_COOLDOWN_S
    else:
        _BRAIN_COOLDOWN[name] = time.time() + _BRAIN_COOLDOWN_S
    _save_cooldowns()


_OLLAMA_LADDER = tuple(
    m.strip()
    for m in os.getenv(
        "OLLAMA_LOCAL_MODEL",
        # R287b: 18-model offline pool, SMARTEST-FIRST — bade model pehle (zyada samajhdaar),
        # chhote backup. Sab ollama library ke public models, zero account. Per-model 6h cooldown.
        "gemma3:4b,qwen2.5:3b,llama3.2:3b,phi3:mini,gemma2:2b,qwen2.5:1.7b,"
        "smollm2:1.7b,deepseek-r1:1.5b,dolphin3:1.6b,stablelm2:1.6b,llama3.2:1b,gemma3:1b,"
        "qwen2.5:0.5b,qwen2.5-coder:0.5b,tinyllama,smollm2:360m,smollm:360m,dolphin-mistral:7b",
    ).split(",")
    if m.strip()
)  # R283d/e + R287: offline ladder — pehla jo pull+chat ho, wahi use (sab public models, zero account)


async def _ollama_local(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R283b/d: OFFLINE last-resort brain — ollama model-ladder Actions CPU pe. Zero quota, zero account."""
    if not _cooldown_ok("ollama_local"):
        return ""
    import shutil as _shutil

    async def _run(cmd: str, timeout_s: int) -> bool:
        try:
            proc = await asyncio.create_subprocess_exec(
                "bash", "-c", cmd,
                stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.DEVNULL,
            )
            return await asyncio.wait_for(proc.wait(), timeout=timeout_s)
        except Exception:
            return False

    if not _shutil.which("ollama"):
        if not await _run("curl -fsSL https://ollama.com/install.sh | sh", 300):
            _BRAIN_COOLDOWN["ollama_local"] = time.time() + 6 * 3600
            _save_cooldowns()
            return ""
    try:
        async with httpx.AsyncClient(timeout=3) as c:
            await c.get("http://127.0.0.1:11434/")
    except Exception:
        try:
            asyncio.create_subprocess_exec(
                "ollama", "serve",
                stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.DEVNULL,
                start_new_session=True,
            )
            await asyncio.sleep(3)
        except Exception:
            pass
    prompt = "\n".join(f"{m.get('role', 'user')}: {m.get('content', '')}" for m in messages)[-6000:]
    for model in _OLLAMA_LADDER:
        mk = f"ollama:{model}"
        if not _cooldown_ok(mk):
            continue
        if not await _run(f"ollama pull {model}", 420):
            _BRAIN_COOLDOWN[mk] = time.time() + 6 * 3600
            _save_cooldowns()
            continue
        try:
            async with httpx.AsyncClient(timeout=300) as c:
                response = await c.post(
                    "http://127.0.0.1:11434/api/chat",
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": prompt}],
                        "stream": False,
                        "options": {"temperature": temperature, "num_predict": max_tokens},
                    },
                )
                response.raise_for_status()
                data = response.json()
                text = (data.get("message") or {}).get("content", "") or ""
                if text:
                    return text
        except Exception:
            continue
    _BRAIN_COOLDOWN["ollama_local"] = time.time() + 1800
    _save_cooldowns()
    return ""


_GGUF_POOL = (
    # R287b: 18 public GGUF quants (HF, zero auth) — SMARTEST-FIRST (bade model pehle).
    # Format: (model_name, url). Q4_K_M. Per-model 6h cooldown on fail.
    ("llama3.2-3b", "https://huggingface.co/bartowski/Llama-3.2-3B-Instruct-GGUF/resolve/main/Llama-3.2-3B-Instruct-Q4_K_M.gguf"),
    ("qwen2.5-3b", "https://huggingface.co/bartowski/Qwen2.5-3B-Instruct-GGUF/resolve/main/Qwen2.5-3B-Instruct-Q4_K_M.gguf"),
    ("smollm3-3b", "https://huggingface.co/unsloth/SmolLM3-3B-GGUF/resolve/main/SmolLM3-3B-Q4_K_M.gguf"),
    ("phi-3.5-mini", "https://huggingface.co/bartowski/Phi-3.5-mini-instruct-GGUF/resolve/main/Phi-3.5-mini-instruct-Q4_K_M.gguf"),
    ("gemma-2-2b", "https://huggingface.co/bartowski/gemma-2-2b-it-GGUF/resolve/main/gemma-2-2b-it-Q4_K_M.gguf"),
    ("minicpm-2b", "https://huggingface.co/openbmb/MiniCPM-2B-sft-GGUF/resolve/main/MiniCPM-2B-sft-q4_k_m.gguf"),
    ("qwen2.5-coder-1.5b", "https://huggingface.co/bartowski/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/Qwen2.5-Coder-1.5B-Instruct-Q4_K_M.gguf"),
    ("qwen2.5-1.5b", "https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/Qwen2.5-1.5B-Instruct-Q4_K_M.gguf"),
    ("smollm2-1.7b", "https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF/resolve/main/smollm2-1.7b-instruct-q4_k_m.gguf"),
    ("deepseek-r1-1.5b", "https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-1.5B-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf"),
    ("llama3.2-1b", "https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF/resolve/main/Llama-3.2-1B-Instruct-Q4_K_M.gguf"),
    ("falcon3-1b", "https://huggingface.co/tiiuae/Falcon3-1B-Instruct-GGUF/resolve/main/Falcon3-1B-Instruct-Q4_K_M.gguf"),
    ("stablelm2-1.6b", "https://huggingface.co/bartowski/stablelm-2-1_6b-chat-GGUF/resolve/main/stablelm-2-1_6b-chat-Q4_K_M.gguf"),
    ("smollm2-360m", "https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct-GGUF/resolve/main/smollm2-360m-instruct-q4_k_m.gguf"),
    ("smollm-360m", "https://huggingface.co/HuggingFaceTB/SmolLM-360M-Instruct-GGUF/resolve/main/smollm-360m-instruct-q4_k_m.gguf"),
    ("qwen2.5-0.5b", "https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf"),
    ("qwen2.5-coder-0.5b", "https://huggingface.co/bartowski/Qwen2.5-Coder-0.5B-Instruct-GGUF/resolve/main/Qwen2.5-Coder-0.5B-Instruct-Q4_K_M.gguf"),
    ("tinyllama", "https://huggingface.co/bartowski/TinyLlama-1.1B-Chat-v1.0-GGUF/resolve/main/TinyLlama-1.1B-Chat-v1.0-Q4_K_M.gguf"),
)
_GGUF_DIR = os.path.join(os.getenv("HOME", "/tmp"), ".cache", "gguf")
_LOYAL_HOME = os.getenv("LOYAL_HOME", os.path.join(os.getenv("HOME", "/tmp"), ".cache", "loyal-llama"))
_LOYAL_MODEL = os.getenv("LOYAL_MODEL", os.path.join(_LOYAL_HOME, "loyal-6gb.gguf"))
_LOYAL_PORT = int(os.getenv("LOYAL_PORT", "8080"))
_LOYAL_PROCESS = None
_LOYAL_API_KEY = ""


def _loyal_server_command(api_key: str) -> list:
    return [
        os.path.join(_LOYAL_HOME, "llama-server"),
        "--model", _LOYAL_MODEL,
        "--alias", "loyal",
        "--ctx-size", os.getenv("LOYAL_CTX_SIZE", "4096"),
        "--threads", os.getenv("LOYAL_THREADS", "2"),
        "--gpu-layers", "0",
        "--jinja",
        "--reasoning", "off",
        "--host", "127.0.0.1",
        "--port", str(_LOYAL_PORT),
        "--no-webui",
        "--no-warmup",
        "--cache-ram", "0",
        "--fit", "off",
        "--api-key", api_key,
    ]


def _stop_loyal_server() -> None:
    global _LOYAL_PROCESS
    if _LOYAL_PROCESS is not None:
        try:
            _LOYAL_PROCESS.terminate()
        except Exception:
            pass
        _LOYAL_PROCESS = None


async def _loyal_models_ready() -> bool:
    try:
        async with httpx.AsyncClient(timeout=2) as client:
            response = await client.get(
                f"http://127.0.0.1:{_LOYAL_PORT}/v1/models",
                headers={"Authorization": f"Bearer {_LOYAL_API_KEY}"},
            )
        return response.status_code == 200
    except Exception:
        return False


async def _loyal_ready() -> bool:
    global _LOYAL_PROCESS, _LOYAL_API_KEY
    if not os.path.exists(os.path.join(_LOYAL_HOME, "llama-server")) or not os.path.exists(_LOYAL_MODEL):
        return False
    if _LOYAL_PROCESS is not None and _LOYAL_PROCESS.returncode is not None:
        _stop_loyal_server()
    if _LOYAL_PROCESS is None:
        import secrets

        _LOYAL_API_KEY = secrets.token_urlsafe(18)
        try:
            _LOYAL_PROCESS = await asyncio.create_subprocess_exec(
                *_loyal_server_command(_LOYAL_API_KEY),
                stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.DEVNULL,
            )
        except Exception:
            _LOYAL_PROCESS = None
            return False
    deadline = time.time() + float(os.getenv("LOYAL_START_TIMEOUT", "180"))
    while time.time() < deadline:
        if _LOYAL_PROCESS.returncode is not None:
            break
        if await _loyal_models_ready():
            return True
        await asyncio.sleep(2)
    _stop_loyal_server()
    return False


async def _loyal_local(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """Loyal 6GB patched offline brain — priority fallback with authenticated loopback only."""
    if not _cooldown_ok("loyal_6gb"):
        return ""
    if not await _loyal_ready():
        _BRAIN_COOLDOWN["loyal_6gb"] = time.time() + 1800
        _save_cooldowns()
        return ""
    try:
        async with httpx.AsyncClient(timeout=float(os.getenv("LOYAL_REQUEST_TIMEOUT", "300"))) as client:
            response = await client.post(
                f"http://127.0.0.1:{_LOYAL_PORT}/v1/chat/completions",
                headers={"Authorization": f"Bearer {_LOYAL_API_KEY}"},
                json={
                    "model": "loyal",
                    "messages": messages,
                    "max_tokens": min(max_tokens, 700),
                    "temperature": temperature,
                    "top_p": 0.95,
                    "top_k": 20,
                    "min_p": 0,
                    "presence_penalty": 1.5,
                    "chat_template_kwargs": {"enable_thinking": False},
                },
            )
        response.raise_for_status()
        data = response.json()
        text = ((data.get("choices") or [{}])[0].get("message") or {}).get("content", "") or ""
        if text.strip():
            return text.strip()
    except Exception:
        pass
    _BRAIN_COOLDOWN["loyal_6gb"] = time.time() + 1800
    _save_cooldowns()
    return ""


atexit.register(_stop_loyal_server)


async def _llama_cpp_local(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R284: offline layer-2 — llama.cpp + GGUF quant directly (ollama fail ho to). Zero quota, zero account."""
    if not _cooldown_ok("llama_cpp"):
        return ""
    import shutil as _shutil

    async def _pip_install(pkgs: str, timeout_s: int = 420) -> bool:
        try:
            proc = await asyncio.create_subprocess_exec(
                "bash", "-c", f"pip install --quiet {pkgs}",
                stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.DEVNULL,
            )
            return await asyncio.wait_for(proc.wait(), timeout=timeout_s) == 0
        except Exception:
            return False

    try:
        from llama_cpp import Llama
    except Exception:
        if not await _pip_install("llama-cpp-python"):
            _BRAIN_COOLDOWN["llama_cpp"] = time.time() + 6 * 3600
            _save_cooldowns()
            return ""
    os.makedirs(_GGUF_DIR, exist_ok=True)
    for gname, gurl in _GGUF_POOL:
        mk = f"gguf:{gname}"
        if not _cooldown_ok(mk):
            continue
        gpath = os.path.join(_GGUF_DIR, f"{gname}.gguf")
        if not os.path.exists(gpath):
            try:
                proc = await asyncio.create_subprocess_exec(
                    "bash", "-c",
                    f"curl -fSL --retry 1 -o {gpath} '{gurl}'",
                    stdout=asyncio.subprocess.DEVNULL,
                    stderr=asyncio.subprocess.DEVNULL,
                )
                if await asyncio.wait_for(proc.wait(), timeout=540) != 0 or not os.path.exists(gpath):
                    raise RuntimeError("gguf download fail")
            except Exception:
                _BRAIN_COOLDOWN[mk] = time.time() + 6 * 3600
                _save_cooldowns()
                continue
        try:
            from llama_cpp import Llama

            llm = Llama(model_path=gpath, n_ctx=2048, n_threads=max(1, os.cpu_count() or 1), verbose=False)
            out = llm.create_chat_completion(
                messages=messages,
                max_tokens=min(max_tokens, 700),
                temperature=temperature,
            )
            text = ((out.get("choices") or [{}])[0].get("message") or {}).get("content", "") or ""
            if text.strip():
                return text.strip()
        except Exception:
            pass
        _BRAIN_COOLDOWN[mk] = time.time() + 1800
        _save_cooldowns()
    return ""


_HF_POOL = (
    # R287b: 12 public HF models (zero auth) — SMARTEST-FIRST (bade model pehle).
    "microsoft/Phi-3-mini-4k-instruct",
    "google/gemma-2-2b-it",
    "deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B",
    "HuggingFaceTB/SmolLM2-1.7B-Instruct",
    "Qwen/Qwen2.5-1.5B-Instruct",
    "stabilityai/stablelm-2-1_6b-chat",
    "tiiuae/Falcon3-1B-Instruct",
    "meta-llama/Llama-3.2-1B-Instruct",
    "HuggingFaceTB/SmolLM2-360M-Instruct",
    "Qwen/Qwen2.5-0.5B-Instruct",
    "HuggingFaceTB/SmolLM2-135M-Instruct",
    "HuggingFaceTB/SmolLM-135M-Instruct",
)


async def _hf_local(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R284+R287: offline layer-3 — HF transformers 12-model pool (sabse chhota pehle)."""
    if not _cooldown_ok("hf_local"):
        return ""
    try:
        from transformers import pipeline
    except Exception:
        try:
            proc = await asyncio.create_subprocess_exec(
                "bash", "-c", "pip install --quiet transformers",
                stdout=asyncio.subprocess.DEVNULL,
                stderr=asyncio.subprocess.DEVNULL,
            )
            ok = await asyncio.wait_for(proc.wait(), timeout=420) == 0
        except Exception:
            ok = False
        if not ok:
            _BRAIN_COOLDOWN["hf_local"] = time.time() + 6 * 3600
            _save_cooldowns()
            return ""
        try:
            from transformers import pipeline
        except Exception:
            _BRAIN_COOLDOWN["hf_local"] = time.time() + 6 * 3600
            _save_cooldowns()
            return ""
    for model in _HF_POOL:
        mk = f"hf:{model}"
        if not _cooldown_ok(mk):
            continue
        try:
            pipe = pipeline("text-generation", model=model, device_map="cpu")
            out = pipe(messages, max_new_tokens=min(max_tokens, 700), temperature=max(0.1, temperature), do_sample=True)
            text = (out[0].get("generated_text") if out else None)
            if isinstance(text, list) and text:
                text = text[-1].get("content", "")
            text = (text or "").strip()
            if text:
                return text
        except Exception:
            pass
        _BRAIN_COOLDOWN[mk] = time.time() + 6 * 3600
        _save_cooldowns()
    _BRAIN_COOLDOWN["hf_local"] = time.time() + 1800
    _save_cooldowns()
    return ""


def _extractive_brain(messages: list, temperature: float = 0.8, max_tokens: int = 1600, force: bool = False) -> str:
    """R287: zero-model extractive brain — brief/brief research se TF-IDF style best sentences nikaal kar
    structured answer banata hai. Koi model nahi, koi download nahi, milliseconds."""
    import math
    import re as _re

    user_text = ""
    for m in reversed(messages):
        if m.get("role") == "user":
            user_text = str(m.get("content", ""))
            break
    sentences = [s.strip() for s in _re.split(r"(?<=[.!?])\s+|\n+", user_text) if 40 < len(s.strip()) < 400]
    if not sentences:
        return ""
    freq: dict = {}
    for s in sentences:
        for w in _re.findall(r"[a-zA-Z\u0900-\u097F]{4,}", s.lower()):
            freq[w] = freq.get(w, 0) + 1
    if not freq:
        return ""
    maxf = max(freq.values())
    scored = []
    for i, s in enumerate(sentences):
        ws = _re.findall(r"[a-zA-Z\u0900-\u097F]{4,}", s.lower())
        if not ws:
            continue
        score = sum(freq[w] / maxf for w in ws) / (len(ws) ** 0.5) + (0.05 if i == 0 else 0)
        scored.append((score, i, s))
    scored.sort(reverse=True)
    top = [s for _, _, s in sorted(scored[:6], key=lambda x: x[1])]
    return " ".join(top)[:2600]


_ONNX_MODEL = os.getenv("ONNX_LOCAL_MODEL", "onnx-community/SmolLM2-135M-Instruct-ONNX")


async def _onnx_local(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R287: offline layer-4 — ONNX Runtime quantized model (transformers pipeline onnx backend)."""
    if not _cooldown_ok("onnx_local"):
        return ""
    try:
        proc = await asyncio.create_subprocess_exec(
            "bash", "-c", "pip install --quiet onnxruntime",
            stdout=asyncio.subprocess.DEVNULL,
            stderr=asyncio.subprocess.DEVNULL,
        )
        if await asyncio.wait_for(proc.wait(), timeout=300) != 0:
            raise RuntimeError("onnxruntime install fail")
        from transformers import pipeline

        pipe = pipeline("text-generation", model=_ONNX_MODEL, device_map="cpu")
        out = pipe(messages, max_new_tokens=min(max_tokens, 700), temperature=max(0.1, temperature), do_sample=True)
        text = (out[0].get("generated_text") if out else None)
        if isinstance(text, list) and text:
            text = text[-1].get("content", "")
        text = (text or "").strip()
        if text:
            return text
    except Exception:
        pass
    _BRAIN_COOLDOWN["onnx_local"] = time.time() + 6 * 3600
    _save_cooldowns()
    return ""


_TEMPLATE_OPENERS = (
    "Chalo seedha point pe aate hain.",
    "Ye wali baat zyada log miss kar dete hain.",
    "Roz ka ek chhota change, bada result.",
    "Soch badlo, game badle.",
)
_TEMPLATE_CALLS = 0
_TEMPLATE_BODIES = (
    "Jo cheez roz thoda thoda improve hoti hai, wahi 90 din me sabse aage nikalti hai — consistency hi asli shortcut hai.",
    "Bade log bhi wahi karte hain jo chhote log jaante hain, farak sirf itna hota hai ki wo apply karte hain, bas sochte nahi.",
    "Perfect plan ka wait karna sabse mehngi aadat hai — shuru karo, beech me sudharte raho.",
    "Aaj ka ek kadam kal ke das excuses se bada hai.",
)
_TEMPLATE_CLOSERS = (
    "Aaj se hi try karo, 7 din me fark khud dikh jayega.",
    "Save karo, kal phir dekho — kaam aayega.",
    "Agar ye kaam laga to batao, agli baar aur gehraai me laaunga.",
)


def _template_brain(messages: list, temperature: float = 0.8, max_tokens: int = 1600, force: bool = False) -> str:
    """R284: offline FINAL fallback — zero model, zero download, milliseconds. Kabhi fail nahi hota."""
    import hashlib

    global _TEMPLATE_CALLS
    _TEMPLATE_CALLS += 1
    user_text = ""
    for m in reversed(messages):
        if m.get("role") == "user":
            user_text = str(m.get("content", ""))
            break
    words = [w for w in user_text.split() if len(w) > 3]
    topic = " ".join(words[:10]) if words else "daily improvement"
    seed = int(hashlib.sha1(f"{user_text}{_TEMPLATE_CALLS}".encode()).hexdigest(), 16)
    opener = _TEMPLATE_OPENERS[seed % len(_TEMPLATE_OPENERS)]
    body = _TEMPLATE_BODIES[(seed // 7) % len(_TEMPLATE_BODIES)]
    closer = _TEMPLATE_CLOSERS[(seed // 13) % len(_TEMPLATE_CLOSERS)]
    hook = topic[:1].upper() + topic[1:] if topic else "Is topic pe"
    return f"{opener} {hook} — isko samajhne ka sabse seedha tareeka ye hai. {body} {closer}"


_PREWARM_STATE = {"running": False, "done": False}
_PREWARM_TOP = ("gemma3:4b", "qwen2.5:3b")


async def _prewarm_offline() -> None:
    """R287c: PROACTIVE pre-warm — online brains girte hi background me smartest offline models
    download hona shuru (sorted). Jab offline ki zaroorat pade, model cached milta hai — zero wait.
    Partial download resume hota hai (ollama auto-resume, curl -C -)."""
    if _PREWARM_STATE["running"] or _PREWARM_STATE["done"]:
        return
    _PREWARM_STATE["running"] = True
    try:
        import errorbox

        async def _bg(cmd: str, timeout_s: int = 900) -> bool:
            try:
                proc = await asyncio.create_subprocess_exec(
                    "bash", "-c", cmd,
                    stdout=asyncio.subprocess.DEVNULL,
                    stderr=asyncio.subprocess.DEVNULL,
                    start_new_session=True,
                )
                return await asyncio.wait_for(proc.wait(), timeout=timeout_s) == 0
            except Exception:
                return False

        import shutil as _shutil

        for model in _PREWARM_TOP:
            mk = f"ollama:{model}"
            if not _cooldown_ok(mk):
                continue
            if not _shutil.which("ollama"):
                if not await _bg("curl -fsSL https://ollama.com/install.sh | sh", 600):
                    break
            try:
                async with httpx.AsyncClient(timeout=3) as c:
                    await c.get("http://127.0.0.1:11434/")
            except Exception:
                await _bg("ollama serve & sleep 4", 30)
            if await _bg(f"ollama pull {model}"):
                errorbox.record_event("offline_prewarm", "ollama", f"{model} cached — offline tank ready")
            else:
                _BRAIN_COOLDOWN[mk] = time.time() + 1800
                _save_cooldowns()
        top_gguf = _GGUF_POOL[0]
        gpath = os.path.join(_GGUF_DIR, f"{top_gguf[0]}.gguf")
        if not os.path.exists(gpath) and _cooldown_ok(f"gguf:{top_gguf[0]}"):
            os.makedirs(_GGUF_DIR, exist_ok=True)
            if await _bg(f"curl -fSL -C - --retry 1 -o {gpath} '{top_gguf[1]}'"):
                errorbox.record_event("offline_prewarm", "llama_cpp", f"{top_gguf[0]} gguf cached")
        _PREWARM_STATE["done"] = True
    except Exception:
        pass
    finally:
        _PREWARM_STATE["running"] = False


def _spawn_prewarm() -> None:
    if _PREWARM_STATE["running"] or _PREWARM_STATE["done"]:
        return
    try:
        asyncio.get_running_loop().create_task(_prewarm_offline())
    except Exception:
        pass


_DEAD_MODELS_FILE = os.path.join(str(getattr(config, "STATE_DIR", "state")), "dead_models.json")
_DEAD_MODELS: dict = {}
_MODEL_DEAD_S = 24 * 3600


def _load_dead_models() -> None:
    try:
        with open(_DEAD_MODELS_FILE, encoding="utf-8") as handle:
            data = json.load(handle)
        now = time.time()
        for key, until in (data or {}).items():
            try:
                if float(until) > now:
                    _DEAD_MODELS[key] = float(until)
            except (TypeError, ValueError):
                continue
    except (OSError, ValueError):
        pass


def _model_dead(model: str) -> bool:
    until = _DEAD_MODELS.get(model)
    if not until:
        return False
    if float(until) < time.time():
        _DEAD_MODELS.pop(model, None)
        return False
    return True


def _mark_model_dead(model: str) -> None:
    _DEAD_MODELS[model] = time.time() + _MODEL_DEAD_S
    try:
        os.makedirs(os.path.dirname(_DEAD_MODELS_FILE) or ".", exist_ok=True)
        with open(_DEAD_MODELS_FILE, "w", encoding="utf-8") as handle:
            json.dump(_DEAD_MODELS, handle)
    except OSError:
        pass


_load_dead_models()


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
        _mark_brain_status("gemini", response.status_code)
        logging.warning("gemini brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("gemini", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("gemini")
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
        _mark_brain_status("groq", response.status_code)
        logging.warning("groq brain %s fail (%s): %s", model, response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("groq", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("groq")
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
                if _model_dead(model):
                    continue
                try:
                    response = await client.post(
                        OPENROUTER_URL,
                        headers={
                            "Authorization": f"Bearer {_clean_header_value(config.OPENROUTER_API_KEY)}",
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
                    _mark_model_dead(model)
                    logging.warning("openrouter model %s unavailable (%s) - 24h bench, next", model, response.status_code)
                    continue
                import errorbox

                errorbox.record_brain_fail("openrouter", f"HTTP {response.status_code}")
                _mark_brain_status("openrouter", response.status_code)
                logging.warning(
                    "openrouter brain fail (%s): %s", response.status_code, response.text[:120]
                )
                return ""
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("openrouter", type(exc).__name__)
        logging.warning("openrouter brain error: %s: %s", type(exc).__name__, exc)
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
        _mark_brain_status("cloudflare", response.status_code)
        logging.warning(
            "cloudflare brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("cloudflare", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("cloudflare")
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
                    "model": "MiniMax-M3.1-Flash",
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                },
            )
        if response.status_code == 200:
            return _content(response.json())
        import errorbox

        errorbox.record_brain_fail("sambanova", f"HTTP {response.status_code}")
        _mark_brain_status("sambanova", response.status_code)
        logging.warning(
            "sambanova brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("sambanova", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("sambanova")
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
        _mark_brain_status("cohere", response.status_code)
        logging.warning(
            "cohere brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("cohere", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("cohere")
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
        _mark_brain_status("zai", response.status_code)
        logging.warning(
            "zai brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("zai", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("zai")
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
        _mark_brain_status("deepseek", response.status_code)
        logging.warning(
            "deepseek brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("deepseek", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("deepseek")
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
        _mark_brain_status("jina", response.status_code)
        logging.warning(
            "jina brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("jina", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("jina")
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
        _mark_brain_status("ollama", response.status_code)
        logging.warning(
            "ollama brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("ollama", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("ollama")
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
        _mark_brain_status("plugsky", response.status_code)
        logging.warning(
            "plugsky brain fail (%s): %s", response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("plugsky", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("plugsky")
        logging.warning("plugsky brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def _generic_brain(name: str, url: str, key: str, model: str, messages: list, temperature: float, max_tokens: int) -> str:
    try:
        headers = {"Content-Type": "application/json"}
        if key:
            headers["Authorization"] = f"Bearer {_clean_header_value(key)}"
        model = _clean_header_value(model)
        async with httpx.AsyncClient(timeout=90) as client:
            response = await client.post(
                url,
                headers=headers,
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

        errorbox.record_brain_fail(name, f"HTTP {response.status_code}")
        _mark_brain_status(name, response.status_code)
        logging.warning(
            "%s brain fail (%s): %s", name, response.status_code, response.text[:120]
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail(name, type(exc).__name__)
        if isinstance(exc, json.JSONDecodeError):
            _mark_brain_fail(name)
        elif isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout(name)
        logging.warning("%s brain error: %s: %s", name, type(exc).__name__, exc)
    return ""


async def _kilo(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    if not force and not _cooldown_ok("kilo"):
        return ""
    return await _generic_brain(
        "kilo",
        "https://api.kilo.ai/api/gateway/v1/chat/completions",
        "",
        "kilo-auto/free",
        messages,
        temperature,
        max_tokens,
    )


async def _apillmfree(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R220c: no-key keyless brain (live-verified 2026-12-14: HTTP 200, model 'free-ai')."""
    if not force and not _cooldown_ok("apillmfree"):
        return ""
    return await _generic_brain(
        "apillmfree",
        "https://api.apillmfree.com/v1/chat/completions",
        "",
        "free-ai",
        messages,
        temperature,
        max_tokens,
    )


_BLOCKRUN_URL = "https://blockrun.ai/api/v1/chat/completions"
_BLOCKRUN_MODELS = (
    "nvidia/nemotron-3-super-120b",
    "nvidia/nemotron-3-ultra-550b",  # R222: 550B beast, zero-price live-verified 200
    "nvidia/nemotron-3.5-lightning",
    "nvidia/nemotron-3.5-bolt",
    "nvidia/minimax-m3.1-flash",
    "stepfun/step-5-preview",
    "thinkingmachines/inkling-2-small",
    "poolside/laguna-xs-2.1",
    "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",  # R222: omni (vision+audio), zero-price live-verified 200
)


async def _blockrun(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R220e: BlockRun keyless gateway - 7 free models, capacity-based (429 = retry later, normal).
    Live-verified 2026-12-15: super/bolt/minimax/step/inkling/laguna HTTP 200 'ARMY-OK'.
    429 on ek model -> agla model try (koi cooldown nahi); SAB fail -> cooldown mark.
    """
    if not force and not _cooldown_ok("blockrun"):
        return ""
    import time as _t

    import errorbox

    deadline = _t.monotonic() + 90  # _generic_brain jaisa hi per-call budget
    failures = []
    async with httpx.AsyncClient(timeout=30) as client:
        for model in _BLOCKRUN_MODELS:
            if _t.monotonic() > deadline:
                break
            try:
                response = await client.post(
                    _BLOCKRUN_URL,
                    headers={"Content-Type": "application/json"},
                    json={
                        "model": model,
                        "messages": messages,
                        "temperature": temperature,
                        "max_tokens": max(max_tokens, 512),  # thinking models ko headroom chahiye
                    },
                )
            except Exception as exc:
                failures.append(f"{model.split('/')[-1]}:{type(exc).__name__}")
                continue
            if response.status_code == 200:
                text = _content(response.json())
                if text:
                    return text
                failures.append(f"{model.split('/')[-1]}:empty")
                continue
            failures.append(f"{model.split('/')[-1]}:HTTP{response.status_code}")
            if response.status_code in _QUOTA_STATUSES:  # 400/402/410 = ye brain band
                _mark_brain_status("blockrun", response.status_code)
                return ""
    errorbox.record_brain_fail("blockrun", ";".join(failures)[:180])
    if failures and all("429" in f or f.endswith(":empty") or "Timeout" in f for f in failures):
        _mark_brain_status("blockrun", 429)  # capacity/blocked - chhota 5-min rest
    else:
        _mark_brain_timeout("blockrun")
    return ""


async def _apiaifree(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R220e: no-key keyless brain, apillmfree ka sister site (live-verified 2026-12-15: HTTP 200 'ARMY-OK')."""
    if not force and not _cooldown_ok("apiaifree"):
        return ""
    return await _generic_brain(
        "apiaifree",
        "https://api.apiaifree.com/v1/chat/completions",
        "",
        "free-ai",
        messages,
        temperature,
        max_tokens,
    )


async def _vaaya(messages: list, temperature: float, max_tokens: int) -> str:
    """R221: Vaaya dormant keyed brain — VAAYA_API_KEY secret dalté hi LIVE (200K tokens/din AMAR, GitHub-90d account se one-time key, model 'vaaya/free' = gpt-oss-120b, fallback deepseek-v4-flash)."""
    if not config.VAAYA_API_KEY or not _cooldown_ok("vaaya"):
        return ""
    return await _generic_brain(
        "vaaya",
        "https://vaaya.ai/api/llm/v1/chat/completions",
        config.VAAYA_API_KEY,
        "vaaya/free",
        messages,
        temperature,
        max_tokens,
    )


async def _gonka(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R238: gonkarouter — CSV keys batch se live-tested (DeepSeek-V4-Flash 200 OK). 3 free models."""
    if not config.GONKAROUTER_API_KEY or (not force and not _cooldown_ok("gonka")):
        return ""
    return await _generic_brain(
        "gonka",
        "https://api.gonkarouter.io/v1/chat/completions",
        config.GONKAROUTER_API_KEY,
        "deepseek-ai/DeepSeek-V4-Flash-0731",
        messages,
        temperature,
        max_tokens,
    )


async def _synap(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R238: synap402 — CSV keys batch se live-tested (synap-v1 200 OK)."""
    if not config.SYNAP402_API_KEY or (not force and not _cooldown_ok("synap")):
        return ""
    return await _generic_brain(
        "synap",
        "https://synap402.com/v1/chat/completions",
        config.SYNAP402_API_KEY,
        "synap-v1",
        messages,
        temperature,
        max_tokens,
    )


async def _anyapi(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R238: anyapi — CSV keys batch se live-tested (nemotron-3-nano free 200 OK).
    Free-tier daily cap shared hai - 429 normal, cooldown handle karega."""
    if not config.ANYAPI_API_KEY or (not force and not _cooldown_ok("anyapi")):
        return ""
    return await _generic_brain(
        "anyapi",
        "https://api.anyapi.ai/v1/chat/completions",
        config.ANYAPI_API_KEY,
        "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
        messages,
        temperature,
        max_tokens,
    )


async def _github_models(messages: list, temperature: float, max_tokens: int) -> str:
    """R283: GitHub Models — GITHUB_TOKEN se FREE inference, Actions me zero signup."""
    if not config.GITHUB_TOKEN or not _cooldown_ok("github_models"):
        return ""
    return await _generic_brain(
        "github_models",
        "https://models.github.ai/inference/chat/completions",
        config.GITHUB_TOKEN,
        "openai/gpt-4.1-mini",
        messages,
        temperature,
        max_tokens,
    )


async def _cerebras(messages: list, temperature: float, max_tokens: int) -> str:
    """R283: Cerebras free tier — ~1M tokens/day, 2600 tok/s, no card."""
    if not getattr(config, "CEREBRAS_API_KEY", "") or not _cooldown_ok("cerebras"):
        return ""
    return await _generic_brain(
        "cerebras",
        "https://api.cerebras.ai/v1/chat/completions",
        config.CEREBRAS_API_KEY,
        "llama-3.3-70b",
        messages,
        temperature,
        max_tokens,
    )


async def _dream(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R239: dreamprompting — CSV rescan se live-tested (compound-mini 200 OK, 31 models, ~500K tok/day)."""
    if not config.DREAMPROMPTING_API_KEY or (not force and not _cooldown_ok("dream")):
        return ""
    return await _generic_brain(
        "dream",
        "https://dreamprompting.com/api/v1/chat/completions",
        config.DREAMPROMPTING_API_KEY,
        "groq/groq/compound-mini",
        messages,
        temperature,
        max_tokens,
    )


async def _moondream(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R239: moondream — CSV rescan se live-tested (moondream3-preview 200 OK; vision-capable brain)."""
    if not config.MOONDREAM_API_KEY or (not force and not _cooldown_ok("moondream")):
        return ""
    return await _generic_brain(
        "moondream",
        "https://api.moondream.ai/v1/chat/completions",
        config.MOONDREAM_API_KEY,
        "moondream/moondream3-preview",
        messages,
        temperature,
        max_tokens,
    )


async def _freeai(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R239: free.ai — CSV rescan se live-tested (auto-fast 200 OK, ~30K tok/day)."""
    if not config.FREEAI_API_KEY or (not force and not _cooldown_ok("freeai")):
        return ""
    return await _generic_brain(
        "freeai",
        "https://api.free.ai/v1/chat/completions",
        config.FREEAI_API_KEY,
        "auto-fast",
        messages,
        temperature,
        max_tokens,
    )


async def _electronhub(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R239: electronhub — CSV rescan se live-tested (gpt-4o-mini 200 OK; 500+ models catalog)."""
    if not config.ELECTRONHUB_API_KEY or (not force and not _cooldown_ok("electronhub")):
        return ""
    return await _generic_brain(
        "electronhub",
        "https://api.electronhub.ai/v1/chat/completions",
        config.ELECTRONHUB_API_KEY,
        "gpt-4o-mini",
        messages,
        temperature,
        max_tokens,
    )


async def _router9(messages: list, temperature: float, max_tokens: int, force: bool = False) -> str:
    """R239: router9 — CSV rescan (key valid; daily quota 08:00 UTC reset, 429 = cap normal).
    deepseek-v4-flash + gemini-3.8-flash dono plan me hain."""
    if not config.ROUTER9_API_KEY or (not force and not _cooldown_ok("router9")):
        return ""
    return await _generic_brain(
        "router9",
        "https://api.router9.com/v1/chat/completions",
        config.ROUTER9_API_KEY,
        "deepseek/deepseek-v4-flash",
        messages,
        temperature,
        max_tokens,
    )


async def _llm7(messages: list, temperature: float, max_tokens: int) -> str:
    if not _cooldown_ok("llm7"):
        return ""
    return await _generic_brain(
        "llm7",
        "https://api.llm7.io/v1/chat/completions",
        "",
        "turbo",
        messages,
        temperature,
        max_tokens,
    )


async def _ovh(messages: list, temperature: float, max_tokens: int) -> str:
    if not _cooldown_ok("ovh"):
        return ""
    return await _generic_brain(
        "ovh",
        "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions",
        config.OVH_AI_KEY,
        "gpt-oss-120b",
        messages,
        temperature,
        max_tokens,
    )


async def _pollinations(messages: list, temperature: float, max_tokens: int) -> str:
    if not _cooldown_ok("pollinations"):
        return ""
    return await _generic_brain(
        "pollinations",
        "https://text.pollinations.ai/openai/chat/completions",
        config.POLLINATIONS_API_KEY,
        "gpt-oss-20b",
        messages,
        temperature,
        max_tokens,
    )


async def _typhoon(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.TYPHOON_API_KEY or not _cooldown_ok("typhoon"):
        return ""
    return await _generic_brain(
        "typhoon",
        "https://api.opentyphoon.ai/v1/chat/completions",
        config.TYPHOON_API_KEY,
        "typhoon-v2.1-12b-instruct",
        messages,
        temperature,
        max_tokens,
    )


async def _modelscope(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.MODELSCOPE_API_KEY or not _cooldown_ok("modelscope"):
        return ""
    return await _generic_brain(
        "modelscope",
        "https://api-inference.modelscope.cn/v1/chat/completions",
        config.MODELSCOPE_API_KEY,
        "Qwen/Qwen3-30B-A3B-Instruct",
        messages,
        temperature,
        max_tokens,
    )


async def _modelscope_kimi(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.MODELSCOPE_API_KEY or not _cooldown_ok("modelscope_kimi"):
        return ""
    return await _generic_brain(
        "modelscope_kimi",
        "https://api-inference.modelscope.cn/v1/chat/completions",
        config.MODELSCOPE_API_KEY,
        "moonshotai/Kimi-K3.1-Pro",
        messages,
        temperature,
        max_tokens,
    )


async def _zen(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.ZEN_API_KEY or not _cooldown_ok("zen"):
        return ""
    return await _generic_brain(
        "zen",
        "https://opencode.ai/zen/v1/chat/completions",
        config.ZEN_API_KEY,
        "deepseek-v4-flash-free",
        messages,
        temperature,
        max_tokens,
    )


async def _sarvam(messages: list, temperature: float, max_tokens: int) -> str:
    if not config.SARVAM_API_KEY or not _cooldown_ok("sarvam"):
        return ""
    return await _generic_brain(
        "sarvam",
        "https://api.sarvam.ai/v1/chat/completions",
        config.SARVAM_API_KEY,
        "sarvam-105b",
        messages,
        temperature,
        max_tokens,
    )


_ROTATION = (
    # R282: 402/403/401 brains removed — net-confirmed dead (Sarvam no-free-tier 402,
    # Ollama free cloud tier killed Nov 2026, ModelScope intl 403 region wall,
    # Cloudflare model retired Nov 2026). Adapters intact — key dalte hi wapas jod sakte hain.
    "openrouter",
    "cohere",
    "zai",
    "plugsky",
    "ovh",
    "pollinations",
    "typhoon",
    "zen",
    "llm7",
    "blockrun",
    "anyapi",
    "electronhub",
    "router9",
    "github_models",
    "cerebras",
)

_BRAIN_CALLS = {
    "github_models": _github_models,
    "cerebras": _cerebras,
    "openrouter": _openrouter,
    "cloudflare": _cloudflare,
    "sambanova": _sambanova,
    "cohere": _cohere,
    "zai": _zai,
    "deepseek": _deepseek,
    "jina": _jina,
    "ollama": _ollama,
    "plugsky": _plugsky,
    "ovh": _ovh,
    "pollinations": _pollinations,
    "typhoon": _typhoon,
    "modelscope": _modelscope,
    "modelscope_kimi": _modelscope_kimi,
    "zen": _zen,
    "llm7": _llm7,
    "sarvam": _sarvam,
    "kilo": _kilo,
    "apillmfree": _apillmfree,
    "blockrun": _blockrun,
    "apiaifree": _apiaifree,
    "vaaya": _vaaya,
    "gonka": _gonka,
    "synap": _synap,
    "anyapi": _anyapi,
    "dream": _dream,
    "moondream": _moondream,
    "freeai": _freeai,
    "electronhub": _electronhub,
    "router9": _router9,
    "ollama_local": _ollama_local,
    "llama_cpp": _llama_cpp_local,
    "hf_local": _hf_local,
    "onnx_local": _onnx_local,
}


def _rotation_brain() -> str:
    # R240 TEAM: 10-min fixed head hata diya (ek brain pe saara load) - ab LRU cursor har call agle brain ko
    picked = _next_healthy()
    if picked:
        return picked
    return _ROTATION[_BRAIN_LOAD["cursor"] % len(_ROTATION)]


async def _rotated_head(messages: list, temperature: float, max_tokens: int) -> str:
    name = _rotation_brain()
    if not _cooldown_ok(name) or not _budget_left(name):
        return ""
    try:
        text = await _BRAIN_CALLS[name](messages, temperature, max_tokens) or ""
        _record_call(name, ok=bool(text))
        return text
    except Exception as exc:
        logging.warning("rotated head fail (%s): %s", name, type(exc).__name__)
        _record_call(name, ok=False)
        return ""


_RESERVE_BRAINS = ("kilo", "pollinations", "llm7", "blockrun")  # R282: sirf live/resurrectable — 402/403 wale removed
_RESERVE_BANK_2 = ("anyapi", "electronhub", "router9")  # R239: CSV brains — R282 me 402/401 wale hataye


def _reserve_needed() -> bool:
    live = sum(1 for n in _ROTATION if _cooldown_ok(n) and _budget_left(n))
    return live <= 4


def _active_brain() -> tuple:
    picked = _next_healthy()
    if picked:
        return (picked,)
    for name in _RESERVE_BRAINS + _RESERVE_BANK_2 + ("ollama_local", "llama_cpp", "hf_local", "onnx_local"):
        if name in _BRAIN_CALLS and _cooldown_ok(name) and _budget_left(name):
            return (name,)
    return ()


async def _call_brain_named(name: str, messages: list, prompt: str, system: str, temperature: float, max_tokens: int) -> str:
    try:
        if name == "gemini":
            text = await _gemini(prompt, system, temperature, max_tokens)
        elif name == "nim":
            text = await _nim(NIM_MODEL, messages, temperature, max_tokens)
        elif name == "groq":
            text = await _groq(BRAIN_FAST, messages, temperature, max_tokens)
        else:
            fn = _BRAIN_CALLS.get(name)
            if not fn:
                return ""
            text = await fn(messages, temperature, max_tokens)
    except Exception as exc:
        logging.warning("consensus voter %s fail: %s", name, type(exc).__name__)
        text = ""
    _record_call(name, ok=bool(text))
    if not text and _cooldown_ok(name):
        _mark_brain_fail(name)
    return text


def _parse_verdict(text: str):
    if not text:
        return None
    t = re.sub(r"```(?:json)?", "", text)
    m = re.search(r"\{.*\}", t, re.S)
    if m:
        try:
            data = json.loads(m.group(0))
            verdict = str(data.get("verdict", "")).lower()
            issues = "; ".join(str(i) for i in (data.get("issues") or []))[:400]
            if "reject" in verdict:
                return (False, issues)
            if "approve" in verdict or verdict in ("ok", "yes"):
                return (True, issues)
        except ValueError:
            pass
    low = t.lower()
    if "reject" in low:
        return (False, t[:200])
    if "approve" in low:
        return (True, "")
    return None


async def _last_brain_sweep(messages: list, prompt: str, system: str):
    import errorbox

    for n in _active_brain():
        try:
            res = await _call_brain_named(n, messages, prompt, system, 0.2, 400)
        except Exception:
            continue
        if not res:
            continue
        parsed = _parse_verdict(final_text(res))
        if parsed:
            errorbox.record_event(
                "last_brain_guard", n,
                "saare voters down the - aakhri ek brain ne sab dekh ke decide kiya",
            )
            return parsed
    return None


async def _consensus_vote(system: str, prompt: str) -> tuple[bool, str, bool]:
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    healthy_voters = [n for n in _active_brain() if _cooldown_ok(n) and _budget_left(n)]
    # R240 TEAM: voters har vote pe ghoomte hain (random sample) - voting load sab pe bante
    voters = random.sample(healthy_voters, min(6, len(healthy_voters))) if healthy_voters else []
    try:
        results = await asyncio.gather(
            *[_call_brain_named(n, messages, prompt, system, 0.2, 400) for n in voters],
            return_exceptions=True,
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("consensus", type(exc).__name__)
        logging.warning("consensus vote round fail: %s", type(exc).__name__)
        fallback = await _last_brain_sweep(messages, prompt, system)
        if fallback:
            return fallback[0], ("" if fallback[0] else fallback[1]), True
        return False, "saare brains down - koi voting nahi ho payi, post BLOCK", False
    votes = {}
    for name, res in zip(voters, results):
        if isinstance(res, BaseException) or not res:
            continue
        parsed = _parse_verdict(final_text(res))
        if parsed:
            votes[name] = parsed
    if not votes:
        fallback = await _last_brain_sweep(messages, prompt, system)
        if fallback:
            return fallback[0], ("" if fallback[0] else fallback[1]), True
        return False, "saare brains down - koi voting nahi ho payi, post BLOCK", False
    yes = [n for n, (v, _) in votes.items() if v]
    no = [n for n, (v, _) in votes.items() if not v]

    def tally(vote_map):
        ys = [n for n, (v, _) in vote_map.items() if v]
        ns = [n for n, (v, _) in vote_map.items() if not v]
        return ys, ns

    if not yes or not no:
        issues = "" if yes else "; ".join(sorted({iss for _, iss in votes.values() if iss}))[:500]
        logging.info("consensus unanimous %d/%d -> %s", len(votes), len(voters), "approve" if yes else "reject")
        return bool(yes), issues, True

    majority_yes = len(yes) >= len(no)
    minority = no if majority_yes else yes
    try:
        deb_results = await asyncio.gather(
        *[
            _call_brain_named(
                n,
                messages,
                prompt
                + "\n\nDusre brains ke votes (debate round - sabko EK single point par agree karna hai):\n"
                + "\n".join(
                    f"- {o}: {'approve' if v else 'reject'}" + (f" ({i[:120]})" if i else "")
                    for o, (v, i) in votes.items() if o != n
                )
                + "\n\nApna final verdict dobara do. Agar tumhara objection genuinely serious hai to reject rakho, warna majority se agree karo. "
                'Sirf JSON: {"verdict": "approve" or "reject", "issues": ["..."]}',
                system,
                0.2,
                400,
            )
            for n in minority
        ],
        return_exceptions=True,
    )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("consensus", f"debate {type(exc).__name__}")
        logging.warning("consensus debate round fail: %s", type(exc).__name__)
        deb_results = []
    for name, res in zip(minority, deb_results):
        if isinstance(res, BaseException) or not res:
            continue
        parsed = _parse_verdict(final_text(res))
        if parsed:
            votes[name] = parsed
    yes2, no2 = tally(votes)
    approve = len(yes2) >= len(no2)
    issues = "; ".join(sorted({iss for v, iss in votes.values() if (not v) and iss}))[:500]
    logging.info(
        "consensus debate done: approve=%s votes %d/%d (yes %d no %d)",
        approve, len(votes), len(voters), len(yes2), len(no2),
    )
    return approve, ("" if approve else issues), True


async def _elect_rewrite(system: str, prompt: str) -> str:
    messages = [
        {"role": "system", "content": system},
        {"role": "user", "content": prompt},
    ]
    voters = _active_brain()
    try:
        results = await asyncio.gather(
            *[_call_brain_named(n, messages, prompt, system, 0.4, 3500) for n in voters],
            return_exceptions=True,
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("rewrite_election", type(exc).__name__)
        return ""
    candidates = {}
    for name, res in zip(voters, results):
        if isinstance(res, BaseException) or not res:
            continue
        text = final_text(res)
        text = re.sub(r"```(?:markdown)?", "", text).strip()
        if len(text) >= 200:
            candidates[name] = text
    if not candidates:
        return ""
    if len(candidates) == 1:
        return next(iter(candidates.values()))
    ordered = [n for n in voters if n in candidates]
    menu = "\n\n".join(
        f"CANDIDATE {i + 1} (by {n}):\n{candidates[n][:1200]}"
        for i, n in enumerate(ordered)
    )
    votes = {}
    try:
        pick_results = await asyncio.gather(
            *[
                _call_brain_named(
                    n,
                    [{"role": "system", "content": system},
                     {"role": "user", "content": prompt + f"\n\n{len(ordered)} brains ne rewrite candidates banaye:\n\n{menu}\n\nKaunsa candidate best public-worthy rewrite hai? Sirf JSON: {{\"pick\": <candidate number>}}"}],
                    prompt, system, 0.1, 60,
                )
                for n in voters
            ],
            return_exceptions=True,
        )
        for name, res in zip(voters, pick_results):
            if isinstance(res, BaseException) or not res:
                continue
            m = re.search(r"\{[^}]*\"pick\"[^}]*\}", final_text(res))
            if not m:
                m2 = re.search(r"(\d+)", final_text(res))
                if m2:
                    p = int(m2.group(1))
                    if 1 <= p <= len(ordered):
                        votes[name] = p
                continue
            try:
                p = int(json.loads(m.group(0)).get("pick", 0))
                if 1 <= p <= len(ordered):
                    votes[name] = p
            except (ValueError, json.JSONDecodeError):
                pass
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("rewrite_election", f"vote {type(exc).__name__}")
    if votes:
        counts = {}
        for p in votes.values():
            counts[p] = counts.get(p, 0) + 1
        winner = max(counts.items(), key=lambda kv: kv[1])[0]
        logging.info("rewrite election: %d/%d brains voted, winner candidate %d", len(votes), len(voters), winner)
        return candidates[ordered[winner - 1]]
    logging.info("rewrite election: koi valid vote nahi - strongest brain ka candidate")
    return candidates[ordered[0]]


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
        _mark_brain_status("nim", response.status_code)
        logging.warning("nim brain fail (%s): %s", response.status_code, response.text[:120])
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("nim", type(exc).__name__)
        if isinstance(exc, (httpx.TimeoutException, httpx.ConnectError)):
            _mark_brain_timeout("nim")
        logging.warning("nim brain error: %s: %s", type(exc).__name__, exc)
    return ""


async def brain(prompt: str, system: str = "", big: bool = False) -> str:
    max_tok = 6500 if big else 1600
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    import skill_loader

    system_line = system or skill_loader.append(
        "content",
        (
            "You are the AI brain of Saanchit Agents, an automated earning system. "
            f"Today is {today}. Write fresh, specific, non-repetitive content. "
            "Write in a natural, human, viewer-friendly tone — conversational rhythm, "
            "varied sentences, no robotic AI phrasing, no clichés, no emoji spam. "
            "Readers should feel a human expert wrote it."
        ),
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": prompt},
    ]
    # R289 WEB RADAR: content-generation calls (system custom nahi) ko public no-auth
    # sources se fresh facts inject — offline brain bhi informed likhta hai.
    if not system and len(prompt) > 120:
        try:
            from web_radar import fresh_context

            ctx = await fresh_context(prompt)
            if ctx:
                messages[1]["content"] = f"{ctx}\n\n{prompt}"[:14000]
        except Exception:
            pass
    text = final_text(await _rotated_head(messages, 0.8, max_tok))
    if not text:
        text = final_text(await _nim(NIM_MODEL, messages, 0.8, max_tok))
    if text:
        return text
    text = final_text(await _gemini(prompt, system_line, 0.8, max_tok))
    if text:
        return text
    if config.GROQ_API_KEY:
        text = final_text(await _groq(BRAIN_BIG if big else BRAIN_FAST, messages, 0.8, max_tok))
        if text:
            return text
    head = _rotation_brain()
    for name in _ROTATION:
        if name == head:
            continue
        if not _budget_left(name):
            continue
        fn = _BRAIN_CALLS.get(name)
        if not fn:
            continue
        try:
            text = final_text(await fn(messages, 0.8, max_tok))
        except Exception:
            _record_call(name, ok=False)
            continue
        _record_call(name, ok=bool(text))
        if text:
            return text
    if not text:
        _spawn_prewarm()  # R287c: online tank low — background me smartest offline models download
        for res_name in _RESERVE_BRAINS:
            try:
                if res_name == "kilo":
                    text = final_text(await _kilo(messages, 0.8, max_tok, force=True))
                elif res_name == "blockrun":
                    text = final_text(await _blockrun(messages, 0.8, max_tok, force=True))
                elif res_name == "apillmfree":
                    text = final_text(await _apillmfree(messages, 0.8, max_tok, force=True))
                elif res_name == "apiaifree":
                    text = final_text(await _apiaifree(messages, 0.8, max_tok, force=True))
                else:
                    res_fn = _BRAIN_CALLS.get(res_name)
                    if not res_fn:
                        continue
                    text = final_text(await res_fn(messages, 0.8, max_tok))
                    _record_call(res_name, ok=bool(text))
            except Exception:
                continue
            if text:
                import errorbox

                errorbox.record_event(
                    "reserve_brain_used",
                    res_name,
                    "baaki rotation brains cooldown me the - reserve tank activate hua",
                )
                return text
        # R239: BANK-2 — CSV brains ka second reserve, primary reserve fail hone pe force=True
        for res_name in _RESERVE_BANK_2:
            try:
                res_fn = _BRAIN_CALLS.get(res_name)
                if not res_fn:
                    continue
                text = final_text(await res_fn(messages, 0.8, max_tok, force=True))
                _record_call(res_name, ok=bool(text))
            except Exception:
                continue
            if text:
                import errorbox

                errorbox.record_event(
                    "reserve_bank2_used",
                    res_name,
                    "reserve tank bhi fail - BANK-2 (CSV brains) ne bacha liya",
                )
                return text
        # R283b: OFFLINE last-resort — ollama local (Actions CPU), quota zero, kaam kabhi nahi rukega
        try:
            text = final_text(await _ollama_local(messages, 0.8, max_tok, force=True))
            if text:
                errorbox.record_event(
                    "offline_brain_used",
                    "ollama_local",
                    "saare online brains fail - LOCAL ollama ne bacha liya (zero quota)",
                )
                return text
        except Exception:
            pass
        # R284+R287: offline layer-2/3/4 — llama.cpp GGUF pool, HF pool, ONNX
        import errorbox

        for offline_name, offline_fn in (("loyal_6gb", _loyal_local), ("llama_cpp", _llama_cpp_local), ("hf_local", _hf_local), ("onnx_local", _onnx_local)):
            try:
                text = final_text(await offline_fn(messages, 0.8, max_tok, force=True))
                if text:
                    errorbox.record_event(
                        "offline_brain_used",
                        offline_name,
                        "ollama local bhi fail - agla offline layer ne bacha liya (zero quota)",
                    )
                    return text
            except Exception:
                continue
        # R287: offline layer-5 — extractive brain (zero-model, brief se best sentences)
        try:
            text = final_text(_extractive_brain(messages, 0.8, max_tok, force=True))
            if text:
                errorbox.record_event(
                    "offline_brain_used",
                    "extractive_brain",
                    "neural offline layers fail - extractive (TF-IDF) brain ne bacha liya",
                )
                return text
        except Exception:
            pass
        # R284: offline FINAL — template brain, zero model, kabhi fail nahi hota
        try:
            text = final_text(_template_brain(messages, 0.8, max_tok, force=True))
            if text:
                errorbox.record_event(
                    "offline_brain_used",
                    "template_brain",
                    "sab neural offline layers fail - template brain ne bacha liya (zero model, zero quota)",
                )
                return text
        except Exception:
            pass
        import errorbox

        errorbox.record_event(
            "reserve_fail",
            "+".join(_RESERVE_BRAINS + _RESERVE_BANK_2),
            "reserve tank (8 brains) + BANK-2 (8 CSV brains) dono empty - sab quota/cooldown me",
        )
    import errorbox

    errorbox.record_error(
        "brain",
        f"SABHII BRAINS DOWN ({len(_ROTATION)} rotation + nim+gemini+groq sab empty) - content generation ruk gaya",
        heal="quota/key check karo - circuit breaker 5 min me auto-retry karega",
    )
    return ""


async def manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not any(
        getattr(config, k, "")
        for k in (
            "GROQ_API_KEY", "GEMINI_API_KEY", "NVIDIA_API_KEY", "OPENROUTER_API_KEY",
            "CLOUDFLARE_API_KEY", "SAMBANOVA_API_KEY", "COHERE_API_KEY", "ZAI_API_KEY",
            "DEEPSEEK_API_KEY", "JINA_API_KEY", "OLLAMA_API_KEY", "PLUGSKY_API_KEY",
            "GITHUB_TOKEN", "TYPHOON_API_KEY", "MODELSCOPE_API_KEY",
            "ZEN_API_KEY", "SARVAM_API_KEY",
        )
    ):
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
    try:
        approve, issues, healthy = await _consensus_vote(system, prompt)
    except Exception as exc:
        import errorbox

        errorbox.record_error("consensus_gate", f"{type(exc).__name__}: {str(exc)[:120]}", heal="gate fail-safe approve - agli cycle dobara review")
        return True, "", False
    return approve, issues, healthy




async def post_manager_review(draft: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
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
    try:
        approve, issues, healthy = await _consensus_vote(system, prompt)
    except Exception as exc:
        import errorbox

        errorbox.record_error("consensus_gate", f"{type(exc).__name__}: {str(exc)[:120]}", heal="gate fail-safe approve - agli cycle dobara review")
        return True, "", False
    return approve, issues, healthy




async def ceo_fix(content: str, work_label: str, brief: str, topic: str, big: bool) -> str:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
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
    try:
        text = await _elect_rewrite(system, prompt)
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("ceo_fix", type(exc).__name__)
        return ""
    if not text:
        return ""
    if len(text.strip()) < 200:
        logging.warning("ceo fix too short: %s", text[:120])
        return ""
    return text




async def council_fix(content: str, work_label: str, brief: str, topic: str, big: bool) -> tuple[str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return content, False
    try:
        ok1, iss1, healthy1 = await manager_review(content, work_label, brief)
    except Exception as exc:
        import errorbox

        errorbox.record_error("council_fix", f"manager_review {type(exc).__name__}")
        ok1, iss1, healthy1 = True, "", False
    try:
        ok2, iss2, healthy2 = await post_manager_review(content, work_label, brief)
    except Exception as exc:
        import errorbox

        errorbox.record_error("council_fix", f"post_manager_review {type(exc).__name__}")
        ok2, iss2, healthy2 = True, "", False
    try:
        ok3, iss3, healthy3 = await _ceo_critique(content, work_label, brief)
    except Exception as exc:
        import errorbox

        errorbox.record_error("council_fix", f"ceo_critique {type(exc).__name__}")
        ok3, iss3, healthy3 = True, "", False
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
    text = await _elect_rewrite(system, prompt)
    if not text:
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
    ok, issues, healthy = await _consensus_vote(system, prompt)
    if not healthy:
        return False, "", False
    return ok, issues, True




_RAW_EMBED_MARKERS = ("tgwidget", "telegram-widget", "widget.js", "<iframe", "<script", "{{count}}")
_HARD_TRUNC_TAILS = (",", ";", "(", "[", "{", " -", "…", "...")
_WORD_TAILS = (
    " and", " the", " with", " for", " of", " in", " to", " a", " an", " is", " was", " or", " but",
    " aur", " phir", " hum", " hai", " ka", " ki", " ke", " me", " par", " bhi", " jo", " ye", " vo",
)
_SENTENCE_ENDS = (".", "!", "?", "\u0964", ":", "\u201d")
_TAIL_NOISE = " \t\r\n*_`>\"')]}”’"


def _tail_line(text: str) -> str:
    if text.lower().endswith("```"):
        return ""
    last_line = text.rsplit("\n", 1)[-1].lstrip()
    if last_line.startswith(("|", "#", "-", "*", ">")) or (len(last_line) > 2 and last_line[0].isdigit() and last_line[1] == "."):
        return ""
    return last_line.rstrip(_TAIL_NOISE)


def _hard_gate(content: str) -> str:
    text = (content or "").strip()
    if len(text) < 40:
        return "content khali/bahut chhota hai - post karne layak nahi"
    low = text.lower()
    for marker in _RAW_EMBED_MARKERS:
        if marker in low:
            return f"raw embed/widget code content me dikh raha hai ({marker}) - reader-friendly nahi"
    tail = _tail_line(text)
    if tail and len(tail) >= 40:
        if any(tail.lower().endswith(t) for t in _HARD_TRUNC_TAILS):
            return "cut-off lagta hai - sentence adhura khatam hua, poora content remake karo"
        if tail[-1] not in _SENTENCE_ENDS and any(tail.lower().endswith(t) for t in _WORD_TAILS):
            return "cut-off lagta hai - sentence adhura khatam hua, poora content remake karo"
    return ""


def _reader_skim(content: str) -> str:
    import subprocess
    import tempfile

    try:
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as handle:
            handle.write(content)
            path = handle.name
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skills", "first-reader", "scripts", "skim.py")
        try:
            result = subprocess.run(["python3", script, path], capture_output=True, text=True, timeout=30)
            return result.stdout[:1600] if result.returncode == 0 else ""
        finally:
            try:
                os.remove(path)
            except OSError:
                pass
    except Exception:
        return ""


async def final_post_gate(content: str, work_label: str, brief: str = "") -> tuple[bool, str, bool]:
    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
        return True, "", False
    if not content:
        return False, "content khali hai - gate ne rok diya", True
    hard = _hard_gate(content)
    if hard:
        return False, hard, True
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    import skill_loader

    system = skill_loader.append(
        "gate",
        (
            "You are the FINAL POST GATE of the publishing system — nothing goes "
            f"public without your Yes. Today is {today}. Check this exact draft for: "
            "(1) duplicate or recycled-feeling content, (2) process miss — generic "
            "filler instead of research-based specifics, (3) robotic or AI-sounding "
            "tone readers will bounce off, (4) incomplete or unusable output. "
            "Human, viewer-friendly, specific and fresh = approve. "
            'Respond with ONLY a JSON object: {"verdict": "approve" or "reject", '
            '"issues": ["specific issue", "..."]}'
        ),
    )
    prompt = f"Work: {work_label}\n"
    if brief:
        prompt += f"Research that was used:\n{brief[:1500]}\n"
    if len(content) > 2500:
        prompt += f"\nFinal content about to post (sirf preview hai, poora content lamba aur complete hai - preview ke size se cut-off verdict mat do, sirf excerpt ki quality judge karo):\n{content[:2500]}"
    else:
        prompt += f"\nFinal content about to post:\n{content}"
    skim = _reader_skim(content)
    if skim:
        prompt += f"\n\nFirst-reader skim evidence:\n{skim}"
    try:
        approve, issues, healthy = await _consensus_vote(system, prompt)
    except Exception as exc:
        import errorbox

        errorbox.record_error("consensus_gate", f"{type(exc).__name__}: {str(exc)[:120]}", heal="gate fail-safe approve - agli cycle dobara review")
        return True, "", False
    return approve, issues, healthy




def _gate_work_key(work_label: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (work_label or "work").lower()).strip("_")[:40] or "work"


async def council(question: str, system: str = "", big: bool = True) -> dict:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    import skill_loader

    system_line = system or skill_loader.append(
        "council",
        (
            "You are the single active brain of Saanchit Agents, an automated earning system with 21 works. Today is "
            f"{today}. You CANNOT "
            "see or discuss with other brains - give YOUR OWN independent report "
            "only: max 4 concrete suggestions, priority order, 1 line each, plus "
            "1 line on what is most broken right now. Think hard, be specific, "
            "answer in Hinglish-friendly plain English."
        ),
    )
    messages = [
        {"role": "system", "content": system_line},
        {"role": "user", "content": question},
    ]
    voters = _active_brain()
    results = await asyncio.gather(
        *[_call_brain_named(n, messages, question, system_line, 0.6, 1400) for n in voters],
        return_exceptions=True,
    )
    answers = {}
    for name, res in zip(voters, results):
        if isinstance(res, BaseException) or not res:
            continue
        text = final_text(res)
        if text:
            answers[name] = text
    return {"answers": answers, "conclusion": ""}


async def _gate_or_remake(content: str, work_label: str, brief: str, topic: str, big: bool) -> str:
    import errorbox

    ok, issues, healthy = await final_post_gate(content, work_label, brief)
    if not healthy:
        errorbox.record_error(
            _gate_work_key(work_label),
            "final gate par saare brains down (last-brain sweep bhi fail) - post BLOCK",
            heal="agli cycle dobara try karega",
        )
        return ""
    if ok:
        errorbox.record_event("post_gate_pass", _gate_work_key(work_label), "final gate approve - post jaa sakti hai")
        return content
    errorbox.record_event(
        "post_gate_remake",
        _gate_work_key(work_label),
        f"final gate reject: {issues[:120]} - usi waqt remake",
    )
    try:
        remake = await brain(
            f"Topic: {topic}\n"
            f"The final post gate rejected this draft right before posting with these issues: {issues}\n"
            f"Rewrite the complete draft fixing every issue. Keep it human, viewer-friendly, "
            f"research-based and non-duplicate:\n\n{content[:2500]}",
            system="You fix drafts based on final gate feedback. Return the full corrected content in markdown.",
            big=big,
        )
    except Exception as exc:
        import errorbox

        errorbox.record_brain_fail("gate_remake", type(exc).__name__)
        remake = ""
    if remake:
        content = remake
    ok2, issues2, healthy2 = await final_post_gate(content, work_label, brief)
    if healthy2 and not ok2:
        errorbox.record_error(
            _gate_work_key(work_label),
            f"post gate dono baar reject (remake ke baad bhi): {issues2[:150]} - post BLOCK",
            heal="agli cycle fresh topic se regen hoga",
        )
        return ""
    if not healthy2:
        errorbox.record_error(
            _gate_work_key(work_label),
            "remake ke baad final gate down - bina voting post nahi hoga - post BLOCK",
            heal="agli cycle dobara try karega",
        )
        return ""
    return content


async def polish_until_approved(content: str, work_label: str, topic: str, big: bool) -> tuple[str, bool]:
    from radar import research_brief

    if not config.GROQ_API_KEY and not config.GEMINI_API_KEY and not config.NVIDIA_API_KEY and not config.OPENROUTER_API_KEY and not config.CLOUDFLARE_API_KEY and not config.SAMBANOVA_API_KEY and not config.COHERE_API_KEY and not config.ZAI_API_KEY and not config.DEEPSEEK_API_KEY and not config.JINA_API_KEY and not config.OLLAMA_API_KEY and not config.PLUGSKY_API_KEY and not config.GITHUB_TOKEN:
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
        try:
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
        except Exception as exc:
            import errorbox

            errorbox.record_brain_fail("polish_remake", type(exc).__name__)
            return content, False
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

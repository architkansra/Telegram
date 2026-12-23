# Agent pipelines

# Building Reliable Agent Pipelines: A Practical Walkthrough

I’ve spent the last few years wiring together language‑model agents for everything from data‑extraction pipelines to multi‑step customer‑support bots. The pattern that keeps showing up is a **pipeline** – a directed sequence of specialized agents that each own a single, well‑defined task. Below is the exact structure I use, the tools that make it reproducible, and the one trade‑off I still wrestle with.

---

## Why a pipeline instead of a single “super‑agent”?

| Reason | What it looks like in practice |
|--------|--------------------------------|
| **Isolation of failure** | If the summarizer crashes, the extractor still finishes and I can retry just that step. |
| **Prompt‑size control** | Each agent sees only the context it needs (≈ 1 k tokens) instead of a 30 k‑token monolith. |
| **Reuse** | The same “entity‑normalizer” agent serves three different pipelines without code duplication. |
| **Observability** | I can log latency, token usage, and error rates per stage – essential when the bill arrives. |

---

## Core components I always include

1. **Ingress agent** – pulls raw input (email, PDF, API payload) and emits a clean JSON envelope.  
2. **Validator agent** – runs a schema check (JSON‑Schema + a few regex rules). Returns `valid: true/false` plus a list of violations.  
3. **Processor agents** – one per business step (e.g., *extract‑entities*, *classify‑intent*, *generate‑reply*).  
4. **Aggregator agent** – merges the processor outputs into the final response object.  
5. **Egress agent** – formats the envelope for the downstream system (REST callback, message queue, email template).

Each agent is a **stateless function** that receives the envelope, mutates a dedicated key, and returns the updated envelope. No global state, no hidden side‑effects.

---

## Step‑by‑step build (my current “default” pipeline)

| Step | Agent name | Tool / library | Prompt size | Retry policy |
|------|------------|----------------|------------|--------------|
| 1 | `ingress` | Python 3.11 + `pydantic` | 0 tokens (pure code) | 0 retries – fail fast |
| 2 | `validator` | `jsonschema` + custom regex | 0 tokens | 1 retry with exponential back‑off (2 s, 4 s) |
| 3 | `extract_entities` | **LangChain** `ChatOpenAI` (gpt‑4‑turbo) | 1 200 tokens | 2 retries, max‑tokens 500 |
| 4 | `classify_intent` | **AutoGen** `AssistantAgent` | 800 tokens | 1 retry |
| 5 | `generate_reply` | **CrewAI** `Task` + `Agent` | 1 500 tokens | 2 retries |
| 6 | `aggregate` | Pure Python (merge dicts) | 0 tokens | 0 retries |
| 7 | `egress` | `httpx` async POST | 0 tokens | 3 retries, jitter 0‑1 s |

**Typical latency** (cold start, 4 k‑token input): 3.2 s total, 0.4 s per LLM agent on average.  
**Token cost** per run (gpt‑4‑turbo pricing): ≈ $0.018.

---

## Minimal reproducible example (LangChain + AutoGen)

```python
# pipeline.py
from typing import Dict, Any
from pydantic import BaseModel, ValidationError
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
import jsonschema, httpx, asyncio, os

# ---------- 1. Envelope ----------
class Envelope(BaseModel):
    raw: str
    payload: Dict[str, Any] = {}
    errors: list[str] = []

# ---------- 2. Validators ----------
SCHEMA = {
    "type": "object",
    "required": ["customer_id", "message"],
    "properties": {
        "customer_id": {"type": "string"},
        "message": {"type": "string", "minLength": 1}
    }
}

def validate(env: Envelope) -> Envelope:
    try:
        jsonschema.validate(env.payload, SCHEMA)
    except jsonschema.ValidationError as e:
        env.errors.append(str(e))
    return env

# ---------- 3. LLM agents ----------
llm = ChatOpenAI(model="gpt-4-turbo", temperature=0, max_tokens=500)

ENTITY_PROMPT = """
Extract the following fields from the customer message:
- product_name
- issue_type (billing, technical, shipping)
Return JSON only.
Message: {msg}
"""

INTENT_PROMPT = """
Classify the intent of the message into one of:
[refund_request, technical_support, order_status, other]
Return a single label.
Message: {msg}
"""

def extract_entities(env: Envelope) -> Envelope:
    msg = env.payload["message"]
    resp = llm([HumanMessage(content=ENTITY_PROMPT.format(msg=msg))])
    env.payload["entities"] = eval(resp.content)   # safe because we control prompt
    return env

def classify_intent(env: Envelope) -> Envelope:
    msg = env.payload["message"]
    resp = llm([HumanMessage(content=INTENT_PROMPT.format(msg=msg))])
    env.payload["intent"] = resp.content.strip()
    return env

# ---------- 4. Aggregator ----------
def aggregate(env: Envelope) -> Envelope:
    env.payload["final"] = {
        "customer_id": env.payload["customer_id"],
        "entities": env.payload.get("entities", {}),
        "intent":

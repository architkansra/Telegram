# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner’s Playbook  

When I first tried to stitch together a language model, a vector store, and a few custom tools, the result was a fragile script that broke every time the prompt changed. Over the past few years I’ve refined a repeatable pattern that lets me ship agents that stay stable across model upgrades, data refreshes, and shifting business requirements. Below is the exact workflow I use, the tools I rely on, and the one trade‑off I still accept.

---

## 1. Define the Agent’s Contract First  

Before any code, I write a **contract** – a markdown file that lists:

| Item | Description |
|------|-------------|
| **Goal** | One‑sentence business outcome (e.g., “Generate a compliant GDPR‑ready privacy notice for a new SaaS feature”). |
| **Inputs** | Structured schema (JSON‑Schema) for the data the agent receives. |
| **Outputs** | Expected format, validation rules, and success criteria. |
| **Failure Modes** | What the agent should do when a tool errors, a policy violation is detected, or the model hallucinates. |
| **Version** | Semantic version (e.g., `v1.2.0`) so downstream consumers can pin a stable contract. |

Having this contract in the repo forces every later change to be reviewed against a concrete spec, not a vague “make it better”.

---

## 2. Choose a Minimal, Testable Core  

I keep the **core loop** under 150 lines of Python. The skeleton looks like:

```python
# core/agent.py
from typing import Dict, Any
from pydantic import BaseModel, ValidationError
from tools.registry import ToolRegistry
from llm.client import LLMClient

class AgentInput(BaseModel):
    user_id: str
    request: str
    context: Dict[str, Any] = {}

class AgentOutput(BaseModel):
    answer: str
    citations: list[str] = []
    status: str = "success"

def run_agent(payload: Dict[str, Any]) -> AgentOutput:
    # 1️⃣ Validate contract
    try:
        inp = AgentInput(**payload)
    except ValidationError as e:
        return AgentOutput(answer="", status="invalid_input", citations=[str(e)])

    # 2️⃣ Build prompt from contract + retrieved context
    prompt = build_prompt(inp)

    # 3️⃣ Call LLM with tool‑use enabled
    llm = LLMClient(model="gpt-4o-mini", temperature=0.2)
    response = llm.chat_with_tools(prompt, ToolRegistry.all())

    # 4️⃣ Post‑process & validate output
    try:
        out = AgentOutput(**response.parsed)
    except ValidationError as e:
        return AgentOutput(answer="", status="invalid_output", citations=[str(e)])

    return out
```

*Why this size?*  
- **Fast unit tests** (≈ 30 ms per run).  
- **Easy to swap** the LLM client or tool registry without touching business logic.  
- **Auditable** – every line can be reviewed in a PR.

---

## 3. Tool Registry: One Source of Truth  

All external capabilities (search, DB write, API call, code execution) live in `tools/registry.py`. Each tool implements a **single** `Tool` protocol:

```python
# tools/base.py
from typing import Protocol, Any

class Tool(Protocol):
    name: str
    description: str
    parameters: dict   # JSON‑Schema
    def invoke(self, args: dict) -> Any: ...
```

Concrete example – a **vector‑search** tool:

```python
# tools/vector_search.py
from tools.base import Tool
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

class VectorSearchTool:
    name = "vector_search"
    description = "Retrieve top‑k passages from the knowledge base."
    parameters = {
        "type": "object",
        "properties": {
            "query": {"type": "string"},
            "top_k": {"type": "integer", "default": 5}
        },
        "required": ["query"]
    }

    def __init__(self, collection: str = "docs"):
        self.client = QdrantClient(host="localhost", port=6333)
        self.encoder = SentenceTransformer("all-MiniLM-L6-v2")
        self.collection = collection

    def invoke(self, args: dict) -> list[dict]:
        vec = self.encoder.encode(args["query"]).tolist()
        hits = self.client.search(
            collection_name=self.collection,
            query_vector=vec,
            limit=args.get("top_k", 5)
        )
        return [{"text": h.payload["text"], "score": h.score} for h in hits]
```

**Registration** (once at import time):

```python
# tools/registry.py
from tools.vector_search import VectorSearchTool
from tools.http_request import HttpRequestTool
# … other tools

class ToolRegistry:
    _tools = {
        VectorSearchTool().name: VectorSearchTool(),
        HttpRequestTool().name: HttpRequestTool(),
    }

    @classmethod
    def all(cls) -> list[Tool]:
        return list(cls._tools.values())

    @classmethod
    def get(cls, name: str) -> Tool:
        return cls._tools[name]
```

*Benefit*: Adding a new capability is a single file + one line in `registry.py`. No monkey‑patching, no hidden globals.

---

## 4. Prompt Engineering as Code  

I treat prompts like any other source file – versioned, linted, and unit‑tested. A typical prompt template lives in `prompts/agent_v1.txt`:

```
You are a compliance assistant. Using ONLY the retrieved passages, answer the user's question.
Cite each fact with the passage ID in square brackets.
If the answer cannot be derived from the passages, reply "I don't know" and set status="insufficient_context".
```

The `build_prompt` function injects the contract, retrieved context, and the user request:

```python
# core/prompt.py
from pathlib import Path

TEMPLATE = Path("prompts/agent_v1.txt").read_text()

def build_prompt(inp: AgentInput) -> str:
    # Retrieve context via the vector tool (synchronously for determinism)
    from tools.registry import ToolRegistry
    ctx_tool = ToolRegistry.get("vector_search")
    passages = ctx_tool.invoke({"query": inp.request, "top_k": 5})

    context_block = "\n".join(

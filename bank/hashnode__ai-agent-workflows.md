# AI agent workflows

# Building Reliable AI Agent Workflows

When I first tried to chain a language model with a web‑search tool, the pipeline broke after the third call because the model hallucinated a URL that the search API rejected. That failure taught me to treat every component—prompt, tool, memory, and orchestrator—as a first‑class service with its own contract, retry policy, and observability hook. Below is the exact workflow I now ship to production, stripped of any experimental fluff.

## 1. Define the Agent Contract

| Element | Specification |
|---------|----------------|
| **Input schema** | JSON { “task”: string, “context”: object? } |
| **Output schema** | JSON { “answer”: string, “citations”: string[], “confidence”: number } |
| **SLA** | 95 % of requests ≤ 2 s end‑to‑end, 99 % ≤ 5 s |
| **Error codes** | `TOOL_TIMEOUT`, `SCHEMA_VALIDATION_FAILED`, `MODEL_REFUSAL` |

I encode the contract in a shared OpenAPI file so the orchestrator, the model wrapper, and the tool adapters all validate against the same definition. This eliminates the “field‑mismatch” bugs that used to surface only in staging.

## 2. Choose a Deterministic Orchestrator

I settled on **LangGraph** (v0.2) because it lets me express the workflow as a directed acyclic graph with explicit state checkpoints. The graph looks like this:

```
START → validate_input → retrieve_context → reason → format_output → END
```

Each node is a pure Python function that returns the updated state dict. LangGraph automatically persists the state after every node, so a crash in `reason` can be resumed without re‑running the expensive retrieval step.

## 3. Wrap the LLM with a Retry‑Aware Client

```python
from tenacity import retry, stop_after_attempt, wait_exponential_jitter

class LLMClient:
    def __init__(self, model="gpt-4o-mini", temperature=0.2):
        self.model = model
        self.temperature = temperature

    @retry(
        wait=wait_exponential_jitter(initial=0.5, max=4),
        stop=stop_after_attempt(3),
        reraise=True,
    )
    def complete(self, messages: list[dict]) -> str:
        response = openai.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=self.temperature,
            timeout=12,               # hard timeout per request
        )
        return response.choices[0].message.content
```

*Three attempts with exponential jitter* keep the 95 % SLA intact while absorbing occasional 5xx spikes from the provider. The 12‑second hard timeout prevents a single stuck call from blowing the overall budget.

## 4. Tool Adapters Return Structured Results

Every external capability (search, code execution, database query) implements a tiny protocol:

```python
class ToolResult(TypedDict):
    data: Any
    latency_ms: int
    source: str
```

The search adapter, for example, calls SerpAPI, measures wall‑clock time, and returns a `ToolResult` where `source="serpapi"`. The orchestrator logs `latency_ms` to Prometheus; any tool that exceeds 800 ms on the 99th percentile triggers an alert.

## 5. Memory Management – Fixed‑Size Rolling Buffer

Long‑running agents accumulate context quickly. I store the last **six** interaction turns (user + assistant) in a Redis list capped at 6 items. Each turn is a JSON blob matching the agent contract. When the buffer is full, the oldest turn is evicted before the new one is pushed. This keeps the prompt under 3 k tokens for the chosen model and guarantees deterministic token usage.

## 6. Observability Stack

| Metric | Purpose |
|--------|---------|
| `agent_request_duration_seconds` (histogram) | End‑to‑end latency |
| `agent_node_duration_seconds{node="reason"}` | Spot slow reasoning |
| `agent_tool_errors_total{tool="search"}` | Detect flaky adapters |
| `agent_confidence_bucket` (summary) | Track model certainty |

Grafana dashboards show the 95th‑percentile latency per node; a sudden shift in `reason` usually means the prompt template drifted.

## 7. Deployment Checklist (5 Steps)

1. **Lint contracts** – `make lint-contracts` runs `spectral` against the OpenAPI file.  
2. **Unit‑test each node** – Pytest fixtures feed deterministic state snapshots.  
3. **Load‑test the graph** – `locust -f load_test.py --users 200 --spawn-rate 20` for 10 min; verify SLA.  
4. **Canary rollout** – Deploy to 5 % of traffic, watch `agent_request_duration_seconds` for 30 min.  
5. **Promote** – Flip the feature flag to 100 % once error budget < 0.1 %.

## Honest Trade‑off

The graph‑based orchestrator adds **~150 ms** of overhead per request compared with a flat function chain. For latency‑critical paths (e.g., real‑time chat), I bypass LangGraph and call the LLM client directly, accepting the loss of automatic checkpointing. In batch‑oriented workloads the extra safety margin is worth the cost.

---

### TL;DR

* Define a strict JSON contract and share it via OpenAPI.  
* Use LangGraph for deterministic, checkpointed DAG execution.  
* Wrap the model with a retry‑aware client (3 attempts, exponential jitter, 12 s timeout).  
* Make every tool return a typed `ToolResult` with latency metadata.  
* Keep context in a six‑turn rolling buffer stored in Redis.  
* Instrument every node and tool; alert on 99th‑percentile regressions.  
* Deploy through a five‑step checklist that includes contract linting, unit tests, load testing, canary, and promotion.

Follow these steps and you’ll have an agent workflow that survives provider hiccups, scales to hundreds of concurrent sessions, and remains

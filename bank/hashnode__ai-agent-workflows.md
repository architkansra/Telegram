# AI agent workflows

# Building Reliable AI Agent Workflows

When I first tried to chain multiple language‑model calls together, the process felt like debugging a distributed system without a monitoring stack. After a few months of trial‑and‑error I settled on a pattern that works for production‑grade tasks such as automated code review, research synthesis, and multi‑step data extraction. Below is the exact workflow I use, the tools that make it repeatable, and the one trade‑off I still negotiate.

## 1. Define the agent contract

Each agent gets a **single, well‑scoped responsibility** and a strict input/output schema expressed in JSON Schema. Example for a *Summarizer* agent:

```json
{
  "type": "object",
  "properties": {
    "source_text": { "type": "string", "maxLength": 8000 },
    "max_tokens": { "type": "integer", "minimum": 100, "maximum": 2000 }
  },
  "required": ["source_text", "max_tokens"],
  "additionalProperties": false
}
```

The contract lives in a `contracts/` folder and is version‑controlled. Any change forces a CI check that runs the agent against a golden‑set of 50 test cases.

## 2. Choose the orchestration layer

I evaluated three frameworks and kept the one that gave me deterministic scheduling and built‑in retries:

| Framework | Reason for rejection | Chosen |
|-----------|----------------------|--------|
| **LangChain** (v0.2) | Implicit chaining makes debugging hard; no native DAG visualizer | |
| **AutoGen** (0.9) | Good for conversational loops but heavy for pure data pipelines | |
| **CrewAI** (1.3) | Explicit DAG definition, first‑class retry policy, OpenTelemetry hooks | ✅ |

CrewAI lets me declare the graph in YAML:

```yaml
agents:
  - name: fetcher
    class: agents.FetcherAgent
    retries: 3
    timeout_seconds: 30
  - name: cleaner
    class: agents.CleanerAgent
    retries: 2
  - name: summarizer
    class: agents.SummarizerAgent
    retries: 1
edges:
  - from: fetcher
    to: cleaner
  - from: cleaner
    to: summarizer
```

The YAML is parsed at start‑up, producing a static execution plan that can be visualized with `crewai graph --output png`.

## 3. Implement idempotent agents

Every agent writes its result to a **content‑addressable store** (I use SQLite with a `sha256` primary key). The key is the hash of the input payload plus the agent version. Before executing, the agent checks the store; a hit returns the cached output instantly.

```python
def run(self, payload: dict) -> dict:
    key = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    cached = self.store.get(key)
    if cached:
        return cached
    result = self._core_logic(payload)
    self.store.put(key, result)
    return result
```

This pattern eliminates duplicate LLM calls when the same document re‑enters the pipeline (common in incremental indexing jobs).

## 4. Observability and guardrails

* **Metrics** – Each agent emits `duration_ms`, `token_usage`, and `retry_count` to Prometheus via the OpenTelemetry exporter that CrewAI ships.
* **Guardrails** – A lightweight rule engine (≈200 lines) validates the output schema and enforces a maximum token budget per agent (e.g., summarizer ≤ 1,500 tokens). Violations raise a `GuardrailViolation` exception that triggers the retry policy.
* **Human‑in‑the‑loop** – For any agent whose `confidence_score` (returned by the model) falls below 0.78, the workflow pauses and writes a task to a `review_queue` table. A reviewer can approve, edit, or reject; the decision is stored and the workflow resumes.

## 5. Cost control

Running 5 agents on a 12‑k token document typically consumes **≈ 0.018 USD** (GPT‑4‑Turbo pricing, 2024 rates). I enforce a hard ceiling of **0.05 USD per run** by:

1. Summing `token_usage` after each agent.
2. Aborting the pipeline and raising `BudgetExceeded` if the projection exceeds the ceiling.
3. Falling back to a cheaper model (GPT‑3.5‑Turbo) for the remaining agents.

The fallback is configured once in the YAML (`fallback_model: gpt-3.5-turbo`) and requires no code changes.

## 6. Deployment checklist

| Step | Command | Success criteria |
|------|---------|------------------|
| Lint contracts | `jsonschema -i contracts/*.json` | No errors |
| Unit test agents | `pytest agents/ -q` | 100 % pass |
| Integration test (full DAG) | `crewai run --graph workflow.yaml --fixtures fixtures/` | End‑to‑end latency < 12 s |
| Deploy to Kubernetes | `kubectl apply -f k8s/` | All pods `Running` and `Ready` |
| Smoke test production | `curl -X POST $ENDPOINT/run -d @sample.json` | Returns `status: completed` |

## 7. The honest limitation

**Latency spikes** are the only unpredictable factor. Even with retries and caching, a single LLM call can occasionally take 8–12 seconds under heavy load, pushing the whole DAG past the 12‑second SLA I set for interactive use‑cases. The mitigation (fallback model, async queue) adds complexity and a small quality dip for the fallback path. If strict latency is non‑negotiable, you’ll need a dedicated inference endpoint or a smaller, fine‑tuned model—both of which increase operational overhead.

---

### TL;DR

1. **Contract‑first** agents with JSON Schema.  
2. **CrewAI** for explicit DAG, retries, and OpenTelemetry.  
3. **Idempotent,

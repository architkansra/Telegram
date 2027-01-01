# Agent pipelines

# Building Reliable Agent Pipelines for Automated Workflows  

I’ve spent the last few years wiring together language‑model agents into repeatable pipelines that handle everything from data enrichment to customer‑support triage. Below is the exact structure I use, the tools I depend on, and the trade‑off I still wrestle with.

---

## Why a pipeline instead of a single agent?  

A single agent can answer a prompt, but real‑world tasks usually need **validation, enrichment, and fallback** steps. A pipeline lets me:

1. **Isolate failure domains** – a bad classification doesn’t corrupt the downstream summarizer.  
2. **Reuse components** – the same extractor serves three different workflows.  
3. **Observe each stage** – latency, token usage, and error rates become first‑class metrics.

---

## Design principles I follow  

| Principle | How I enforce it |
|-----------|------------------|
| **Idempotent steps** | Every agent writes to a deterministic key in a Redis hash; re‑running the step overwrites cleanly. |
| **Explicit contracts** | JSON Schema (draft‑07) defines input/output for each agent; a CI job validates the schemas on every push. |
| **Bounded retries** | Each stage gets a max‑retry count of **3** with exponential back‑off (2 s, 4 s, 8 s). |
| **Circuit breaker** | If a stage fails > 5 times in a minute, the pipeline pauses that branch and alerts via PagerDuty. |

---

## Step‑by‑step implementation (my current stack)

1. **Orchestrator** – **Temporal 1.22** (self‑hosted on Kubernetes).  
   *Workflow definition* lives in `workflows/agent_pipeline.py`.  
2. **Agent runtime** – **LangChain 0.1.12** wrapped in a thin FastAPI service (Python 3.11).  
   Each agent is a separate container image (`myorg/extractor:v3.4`, `myorg/classifier:v2.1`, `myorg/summarizer:v1.7`).  
3. **Message bus** – **Redis Streams** (max‑len 10 000) for inter‑stage handoff.  
4. **Observability** – **Prometheus 2.48** + **Grafana 10.2** dashboards; custom metrics: `pipeline_stage_latency_seconds`, `pipeline_stage_tokens_total`.  
5. **Secrets** – **HashiCorp Vault** (KV v2) for API keys; injected at container start via the Vault Agent sidecar.  
6. **Testing harness** – **pytest‑temporal** + **hypothesis** for property‑based input generation; runs on every PR in GitHub Actions (Ubuntu‑latest, 4 CPU, 8 GB RAM).  

**Concrete example** – a “support‑ticket enrichment” pipeline:

```python
# workflows/agent_pipeline.py
@workflow.defn
class EnrichTicket:
    @workflow.run
    async def run(self, ticket_id: str) -> dict:
        # 1️⃣ Extract raw text
        raw = await workflow.execute_activity(
            extract_text, ticket_id, start_to_close_timeout=timedelta(seconds=5)
        )
        # 2️⃣ Classify intent
        intent = await workflow.execute_activity(
            classify_intent, raw, start_to_close_timeout=timedelta(seconds=4)
        )
        # 3️⃣ Pull KB articles
        kb = await workflow.execute_activity(
            fetch_kb, intent, start_to_close_timeout=timedelta(seconds=6)
        )
        # 4️⃣ Summarize for agent
        summary = await workflow.execute_activity(
            summarize, {"raw": raw, "kb": kb}, start_to_close_timeout=timedelta(seconds=8)
        )
        return {"ticket_id": ticket_id, "intent": intent, "summary": summary}
```

Each activity (`extract_text`, `classify_intent`, …) is a thin wrapper that calls the corresponding FastAPI endpoint, validates the JSON Schema response, and pushes the payload onto the next Redis stream.

---

## Monitoring & debugging checklist  

| Metric | Alert threshold | Typical value |
|--------|----------------|---------------|
| `pipeline_stage_latency_seconds` (p95) | > 12 s | 3.2 s |
| `pipeline_stage_tokens_total` (per run) | > 4 000 | 1 850 |
| `circuit_breaker_open_total` | > 0 | 0 |
| `activity_failure_total` | > 2 per minute | 0.1 |

When an alert fires, I open the Temporal Web UI, locate the workflow ID, and replay the failing activity with the exact input payload (stored in the Redis stream). Because every stage is idempotent, a replay never creates duplicate side effects.

---

## One honest limitation  

**Non‑deterministic LLM output still forces retries.** Even with a temperature of 0.0, the classifier occasionally flips between “billing” and “account‑management” for borderline tickets. My current mitigation is a **confidence threshold (≥ 0.78)**; if the model falls below, the pipeline routes the ticket to a human‑in‑the‑loop queue. This adds ~ 15 % manual volume, but it prevents downstream summarizer hallucinations. I have not yet found a fully automated way to eliminate that gray zone without sacrificing recall.

---

## Closing thoughts  

Treating agents as **versioned, contract‑bound services** and stitching them together with a durable orchestrator gives me a system that survives

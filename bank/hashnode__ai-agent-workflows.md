# AI agent workflows

# Building Reliable AI Agent Workflows

I started experimenting with multi‑agent systems when a single‑prompt approach could no longer handle the branching logic of a research‑assistant project. After dozens of iterations I settled on a repeatable pattern that works whether the agents run locally in Docker or on a managed Kubernetes cluster.

## 1. Define a clear contract for each agent  

* **Input schema** – JSON Schema (draft‑07) that lists required fields, types, and enum values.  
* **Output schema** – Same format, plus a `status` field (`success`, `retry`, `fail`).  
* **Side‑effects** – Document any external calls (API, DB, file system) so the orchestrator can roll back.

I keep the contracts in a `contracts/` folder and version them with Git. When an agent’s contract changes, the CI pipeline runs a compatibility check against the previous version.

## 2. Decompose the high‑level goal into atomic tasks  

For a “market‑trend summarizer” the decomposition looks like:

| Step | Agent | Primary tool | Expected latency |
|------|-------|--------------|------------------|
| 1 | `fetcher` | `requests` + `feedparser` | 1.2 s |
| 2 | `cleaner` | `langchain.text_splitter.RecursiveCharacterTextSplitter` (chunk = 500, overlap = 50) | 0.4 s |
| 3 | `embedder` | `sentence‑transformers/all‑mpnet‑base‑v2` (batch = 32) | 2.1 s |
| 4 | `retriever` | Pinecone index (top‑k = 5) | 0.6 s |
| 5 | `summarizer` | OpenAI `gpt‑4o` (max_tokens = 300) | 3.8 s |

Each row becomes a separate Docker image; the orchestrator only needs the image name and the contract.

## 3. Orchestrate with a lightweight state machine  

I use **Temporal** (open‑source) because it gives durable execution, automatic retries, and visibility into each step’s history. The workflow definition is ~120 lines of Python:

```python
@workflow.defn
class TrendSummarizer:
    @workflow.run
    async def run(self, topic: str) -> str:
        raw = await workflow.execute_activity(
            fetcher.fetch, topic, start_to_close_timeout=timedelta(seconds=10)
        )
        chunks = await workflow.execute_activity(
            cleaner.split, raw, start_to_close_timeout=timedelta(seconds=5)
        )
        vectors = await workflow.execute_activity(
            embedder.embed, chunks, start_to_close_timeout=timedelta(seconds=15)
        )
        hits = await workflow.execute_activity(
            retriever.query, vectors, start_to_close_timeout=timedelta(seconds=5)
        )
        summary = await workflow.execute_activity(
            summarizer.generate, hits, start_to_close_timeout=timedelta(seconds=20)
        )
        return summary
```

The state machine guarantees that a failure in `embedder` triggers a retry (up to 3 attempts) without re‑running `fetcher`.

## 4. Observe and iterate  

* **Metrics** – Prometheus scrapes `/metrics` from each container; I track `agent_latency_seconds`, `agent_error_total`, and `workflow_duration_seconds`.  
* **Logging** – Structured JSON logs (level, agent, trace_id, payload_size) go to Loki; a Grafana dashboard shows the 95th‑percentile latency per agent.  
* **A/B testing** – Swap the `summarizer` image between `gpt‑4o` and a fine‑tuned `llama‑3‑8b` by changing the image tag in the workflow registration. No code change required.

## 5. Deploy with confidence  

* **CI** – GitHub Actions builds each image, runs unit tests, and pushes to GHCR.  
* **CD** – Argo CD watches the `manifests/` directory; a new tag triggers a rolling update with `maxSurge=1`, `maxUnavailable=0`.  
* **Canary** – 10 % of traffic routed to the new version for 30 minutes; automatic rollback if `workflow_error_rate` > 2 %.

## Honest limitation  

The biggest trade‑off is **cost vs. latency**. Adding parallel agents (e.g., running three `embedder` replicas) cuts the embedding wall‑clock time from ~2 s to ~0.7 s, but each replica incurs an extra GPU‑hour charge and multiplies the number of OpenAI API calls for the summarizer. In practice I keep the pool at two replicas and accept the 2‑second embedding latency; the budget stays predictable while the end‑to‑end workflow stays under 12 seconds.

---

### Quick checklist for a new workflow  

1. Write JSON contracts for every agent.  
2. Split the problem into ≤ 7 atomic steps (more steps → harder debugging).  
3. Containerize each step; expose a single HTTP `/run` endpoint that validates input/output against the contract.  
4. Model the sequence in Temporal (or your preferred durable executor).  
5. Instrument latency, error rates, and token usage from day 1.  
6. Deploy via GitOps; run a 10 % canary before full rollout.  

Following this pattern has let me ship production‑grade agent pipelines that survive schema changes, model upgrades, and traffic spikes without a full rewrite.

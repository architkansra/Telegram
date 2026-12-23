# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner’s Playbook  

I’ve spent the last few years wiring together language‑model agents for everything from data‑extraction pipelines to multi‑step research assistants. Below is the concrete process I follow each time I need a workflow that runs unattended for days without manual babysitting.

---

## 1. Define the End‑Goal in One Sentence  

Before any code, I write a single, testable objective:  

> “Given a list of 1,000 product URLs, return a CSV with *product name, price, and availability* for each entry.”

A crisp goal lets me measure success (e.g., 98 % coverage, < 2 % hallucination rate) and prevents scope creep.

---

## 2. Decompose Into Atomic Tasks  

| Step | Description | Typical Agent Count |
|------|-------------|---------------------|
| **Fetch** | HTTP GET each URL, handle redirects, retries (3×) | 1 |
| **Parse** | Extract DOM, locate price & stock selectors | 1 |
| **Validate** | Cross‑check price against a known range, flag outliers | 1 |
| **Aggregate** | Write rows to CSV, deduplicate | 1 |

Four agents keep the graph shallow; deeper graphs add latency and debugging surface.

---

## 3. Choose the Orchestration Layer  

| Tool | Why I Use It | Typical Config |
|------|--------------|----------------|
| **LangGraph** (or **LangChain** `RunnableSequence`) | Explicit DAG, built‑in checkpointing | `max_retries=2`, `timeout=30s` |
| **CrewAI** | Role‑based crews, easy human‑in‑the‑loop hooks | `crew_size=4`, `memory=redis` |
| **Custom asyncio + Tenacity** | When I need zero‑dependency control | `retry=stop_after_attempt(3)` |

I default to LangGraph because its visual graph export makes hand‑offs to teammates trivial.

---

## 4. Implement Each Agent as a Pure Function  

```python
async def fetch(url: str) -> str:
    async with aiohttp.ClientSession() as sess:
        for _ in range(3):
            try:
                resp = await sess.get(url, timeout=10)
                resp.raise_for_status()
                return await resp.text()
            except Exception:
                await asyncio.sleep(1)
    raise RuntimeError(f"Failed after retries: {url}")
```

*No global state, no side‑effects.* This makes unit testing a one‑liner and lets the orchestrator replay a single node without re‑running the whole pipeline.

---

## 5. Add Deterministic Guardrails  

1. **Schema validation** – every agent returns a Pydantic model; the orchestrator rejects mismatches instantly.  
2. **Confidence scoring** – the parsing agent emits a `confidence: float` (0‑1). Anything < 0.7 triggers a human‑review queue.  
3. **Idempotency keys** – the fetch agent stores `url → hash(html)` in Redis; re‑runs skip unchanged pages, cutting API calls by ~30 %.

---

## 6. Observability Stack  

| Metric | Tool | Alert Threshold |
|--------|------|-----------------|
| **Latency per node** | Prometheus + Grafana | > 5 s (p95) |
| **Error rate** | Sentry | > 2 % per hour |
| **Hallucination flag rate** | Custom log + Loki | > 1 % of rows |

Dashboards are version‑controlled (JSON) so any environment spins up identical views.

---

## 7. Run a “Smoke‑Test” Suite Before Full Scale  

```bash
pytest -k smoke --maxfail=3 -q
```

The suite exercises each agent with 10 curated URLs (including edge cases: 404, JavaScript‑rendered, price‑in‑meta‑tag). Pass rate must be 100 % before the production run.

---

## 8. Scale Horizontally, Not Vertically  

I spin up a pool of 8‑12 worker containers (Docker Compose / Kubernetes Deployment) each pulling from a shared RabbitMQ queue. The queue depth never exceeds 200 items, keeping memory footprints < 250 MiB per worker.

---

## 9. Post‑Run Audit  

After the batch finishes, a lightweight script:

```python
def audit(csv_path: Path) -> dict:
    df = pd.read_csv(csv_path)
    return {
        "rows": len(df),
        "missing_price": df["price"].isna().sum(),
        "out_of_range": ((df["price"] < 0) | (df["price"] > 10_000)).sum(),
    }
```

If `out_of_range > 5`, I trigger a manual review of the flagged rows.

---

## 10. One Honest Trade‑off  

**Cost vs. Reliability** – Running a 4‑agent graph with retries, guardrails, and a 12‑worker pool on a modest cloud VM costs roughly **$0.12 per 1,000 URLs** (including LLM token usage for the validation agent). Cutting the validation agent saves ~30 % cost but raises hallucination‑related rework from 1 % to ~4 %. I accept the higher spend because downstream manual correction is far more expensive in engineer hours.

---

### TL;DR Checklist  

- [ ] One‑sentence goal + measurable success criteria  
- [ ] 3‑5 atomic agents, each a pure async function  
- [ ] Orchestration via LangGraph (or equivalent) with checkpointing  
- [ ] Pydantic schemas + confidence scores + idempotency keys  
- [ ] Prometheus/Grafana + Sentry + Loki for observability  
- [ ] Smoke‑test suite ≥ 10 curated cases, 100 % pass  
- [ ] Horizontal worker pool (8‑12) behind a

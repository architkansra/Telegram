# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Blueprint  

When I first tried to stitch together a language model, a vector store, and a few custom scripts, the result was a fragile chain that broke the moment a prompt changed or an API throttled. Over the past few years I’ve refined a repeatable pattern that lets me ship agents that stay up for weeks without manual babysitting. Below is the exact structure I use, the tools that make it work, and the one trade‑off I still accept.

---

## 1. Define the Agent’s Contract First  

Before any code, I write a **contract document** (Markdown, 1‑2 pages) that spells out:

| Element | What I Capture |
|---------|----------------|
| **Goal** | One‑sentence outcome (e.g., “Summarize incoming support tickets and suggest a reply”). |
| **Inputs** | Exact schema – JSON, CSV, or API payload – with required fields and data types. |
| **Outputs** | Expected format, success/failure codes, and any side‑effects (email, DB write). |
| **Constraints** | Latency budget (≤ 2 s), token budget (≤ 1 500 tokens), cost ceiling (≤ $0.02 per run). |
| **Failure Modes** | What the caller should see when the agent can’t comply (retry, fallback, escalation). |

Having this contract forces every downstream decision—model choice, prompt design, orchestration—to be justified against a measurable target.

---

## 2. Choose the Right Model Tier  

| Tier | Typical Use | Cost per 1 k tokens (USD) | Latency (ms) |
|------|-------------|---------------------------|--------------|
| **Small (e.g., 7B)** | Classification, extraction, routing | $0.0004 | 120 |
| **Medium (e.g., 13B‑30B)** | Summarization, multi‑step reasoning | $0.0012 | 250 |
| **Large (e.g., 70B+)** | Open‑ended generation, code synthesis | $0.006 | 600 |

I start with the smallest tier that satisfies the contract’s latency and quality thresholds. If the evaluation set (see §4) shows > 5 % error, I step up one tier. This “tier‑ladder” approach keeps the average cost per run under $0.015 for most of my agents.

---

## 3. Prompt Engineering as Code  

I treat prompts like version‑controlled source files:

```
prompts/
├── v1/
│   ├── system.md
│   ├── user_template.md
│   └── few_shot_examples.json
└── v2/
    └── …
```

* **System prompt** – static, defines role, tone, and hard constraints (e.g., “Never reveal internal IDs”).  
* **User template** – Jinja2‑style placeholders for the contract’s input fields.  
* **Few‑shot examples** – 3‑5 curated input/output pairs that cover edge cases (empty fields, ambiguous language).  

Every change goes through a PR, runs the evaluation suite (next section), and only merges when the regression test passes.

---

## 4. Automated Evaluation Loop  

### 4.1 Test Set Construction  

* **Size** – 200‑300 real‑world samples (pulled from production logs, anonymized).  
* **Coverage** – At least 10 % each of: happy path, missing optional fields, adversarial phrasing, out‑of‑domain inputs.  

### 4.2 Metrics  

| Metric | Target |
|--------|--------|
| **Exact‑match accuracy** (for classification) | ≥ 96 % |
| **ROUGE‑L** (for summarization) | ≥ 0.42 |
| **Token usage** | ≤ 1 200 tokens |
| **Latency (p95)** | ≤ 1.8 s |
| **Cost per run** | ≤ $0.018 |

### 4.3 CI Integration  

A GitHub Actions workflow runs on every push to `prompts/`:

```yaml
jobs:
  eval:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install deps
        run: pip install -r requirements.txt
      - name: Run eval
        run: python -m eval.run --prompt-dir prompts/v${{ github.ref_name }} --dataset data/eval.jsonl
      - name: Fail on regression
        if: ${{ steps.eval.outputs.regressed == 'true' }}
        run: exit 1
```

If any metric drops below its target, the workflow fails and the PR cannot be merged.

---

## 5. Orchestration Layer  

I use **Temporal** (or **Prefect** if you prefer a lighter footprint) to turn the agent into a durable workflow:

```python
@workflow.defn
class SummarizeTicket:
    @workflow.run
    async def run(self, ticket: Ticket) -> Summary:
        # 1️⃣ Validate input against contract schema
        validated = validate(ticket, TicketSchema)

        # 2️⃣ Call the LLM activity (retries, timeouts baked in)
        raw = await workflow.execute_activity(
            llm_summarize,
            validated,
            start_to_close_timeout=timedelta(seconds=3),
            retry_policy=RetryPolicy(maximum_attempts=3),
        )

        # 3️⃣ Post‑process & enforce output schema
        summary = parse_and_validate(raw, SummarySchema)

        # 4️⃣ Persist & notify
        await workflow.execute_activity(save_summary, summary)
        await workflow.execute_activity(notify_slack, summary)

        return summary
```

**Why Temporal?**  
* Automatic retries with exponential back‑off.  
* Visibility into every execution (history, stack traces).  
* Ability to pause a workflow for human‑in‑the‑loop review without losing state.

---

## 6. Observability & Guardrails  

| Tool | What I Track |
|------|--------------|
| **OpenTelemetry + Grafana** | End‑to‑end latency, token count, error rates per workflow version. |
| **Prometheus alerts** | `p95_latency > 2s` → page on‑call; `cost_per_run > $0.02` → Slack warning. |
| **LangKit / Guardrails AI** | Runtime checks: PII leakage, disallowed tokens, output schema conformity. |
| **Human‑review queue** | Any run flagged by guardrails lands in a small internal dashboard for a 30‑second

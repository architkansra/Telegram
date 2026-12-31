# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging a document-processing pipeline that kept hallucinating invoice totals. The fix wasn't a better model—it was adding a deterministic validation step that cost $0.002 per run and caught 94% of errors before they hit production.

Here's what I've learned building agent workflows that run unattended for weeks.

## The Architecture That Works

My production workflows follow a three-layer pattern:

**Layer 1: Deterministic preprocessing** — Regex, schema validation, file type checks. Zero LLM calls. This filters 60-80% of garbage inputs before they touch a model.

**Layer 2: Structured LLM calls** — Single-purpose prompts with JSON schemas enforced via `instructor` or `pydantic`. Temperature 0.1. Max tokens capped at actual need. Each call does one thing: extract, classify, summarize, or decide.

**Layer 3: Deterministic post-processing** — Cross-field validation, business rule enforcement, idempotency key generation. Another 15-20% error catch rate here.

The key insight: LLMs are unreliable components. Treat them like flaky third-party APIs—wrap them in circuit breakers, timeouts, and fallback logic.

## Concrete Tool Choices

| Component | What I Use | Why |
|-----------|------------|-----|
| Orchestration | Prefect (self-hosted) | Retries, observability, no vendor lock-in |
| Structured output | instructor + Pydantic | Type-safe, validates before your code sees it |
| Model routing | LiteLLM proxy | Swap providers without code changes |
| Evaluation | Custom eval harness + Braintrust | Regression testing on 200+ golden cases |
| Cost tracking | SQLite + daily cron | $12/month total infra cost |

## A Real Workflow: Contract Review

Input: 50-page PDF → Output: Structured risk flags + summary

```
1. pdfplumber extracts text + tables (deterministic)
2. Chunk by section headers → 12-18 chunks avg
3. Parallel LLM calls (max 4 concurrent):
   - Clause classifier: 8 labels, 94% F1 on eval set
   - Risk extractor: Returns {clause_id, risk_level, evidence_span}
   - Summarizer: 3-sentence plain English per section
4. Merge results → validate cross-references (e.g., termination clause matches notice period)
5. Human review queue for HIGH risk + low confidence (<0.7)
6. Emit JSON + PDF annotation layer
```

**Numbers that matter:**
- 47 seconds median latency (p95: 89s)
- $0.31 average cost per contract
- 2.3% escalation rate to human review
- 99.1% uptime over 8 months

## The Honest Trade-off

**You lose nuance.** My risk extractor misses contextual risks that require reading the whole document—like a force majeure clause that's technically standard but references a jurisdiction-specific statute that changes the interpretation. The chunked approach can't catch that.

I accept this because: (a) full-context calls on 50-page docs exceed context windows or cost $3-5/run, (b) the missed cases are rare and caught in quarterly human audits, (c) the 97.7% that don't escalate save 40+ hours/week of paralegal time.

If you need whole-document reasoning, you need a different architecture—likely multi-pass with a reasoning model, and you'll pay 10-20x more per run.

## Evaluation Is Not Optional

I run three eval types on every deploy:

1. **Unit evals** — 200 golden inputs → expected structured outputs. Pass threshold: 95% exact match on critical fields.
2. **Regression evals** — 50 "tricky" cases that previously failed. Must stay fixed.
3. **A/B shadow runs** — New prompt version processes 10% of live traffic, results compared to production. No user-facing changes until 7-day win rate > 52%.

Skipping evals is how you ship regressions that silently corrupt downstream systems for weeks.

## Start Small

Don't build the orchestrator first. Pick one painful manual task. Write a 50-line script that:
1. Takes one input
2. Calls one structured LLM prompt
3. Validates output deterministically
4. Logs everything to a local SQLite DB

Run it 100 times. Measure failure modes. *Then* add retries, parallelization, human-in-the-loop, observability.

The workflow grows from the problem, not from a framework tutorial.

---

**Want the eval harness template?** I've open-sourced a stripped-down version at `github.com/yourhandle/agent-eval-starter` — includes the SQLite schema, golden case format, and CI pipeline. No framework dependencies.

# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I spent six months last year debugging why my document-processing agent would randomly hallucinate invoice numbers. The problem wasn't the model—it was that I'd built a chain of prompts instead of a workflow with guardrails. Here's what I learned building agent systems that run unattended for weeks.

## The Architecture That Survives Contact With Reality

Most tutorials show you a single prompt that calls a tool. Production systems need three layers:

**Layer 1: The Planner** — Breaks a high-level goal into ordered steps with explicit success criteria. I use a separate LLM call with a structured output schema (Pydantic models validated before execution). The planner never executes tools; it only emits a JSON plan.

**Layer 2: The Executor** — Runs each step with a timeout, retry policy, and circuit breaker. Each tool call gets its own context window with only the relevant slice of state. No megaprompts.

**Layer 3: The Verifier** — After each step, a lightweight validator checks the output against the step's success criteria. If it fails, the executor retries (max 2) with a corrected prompt. If it still fails, the workflow pauses and alerts me via PagerDuty.

This separation means when the OCR tool returns garbage on a scanned receipt, the verifier catches it before the downstream classification step poisons the database.

## Concrete Tool Choices and Numbers

| Component | What I Use | Why |
|-----------|------------|-----|
| Orchestration | Temporal.io | Durable execution, built-in retries, visibility |
| Structured output | Instructor + Pydantic | Schema validation at the boundary |
| Vector search | Qdrant (self-hosted) | Filterable metadata, no cold starts |
| Observability | Langfuse + Grafana | Traces, costs, eval scores in one dashboard |
| Human-in-the-loop | Slack workflow + Temporal signals | Pausable, auditable approvals |

Typical latency budget per workflow: **8–12 seconds** end-to-end for a 5-step document extraction. Cost: **$0.03–0.08** per run on GPT-4o-mini with ~2,000 input / 500 output tokens average.

## The Prompt Pattern That Prevents Drift

Every tool call uses this template structure:

```python
SYSTEM = """You are a {role}. 
Output ONLY valid JSON matching the schema.
If uncertain, set confidence < 0.7 and explain in 'reasoning' field."""

USER = """Context: {relevant_state_slice}
Task: {specific_instruction}
Constraints: {hard_rules}
Schema: {json_schema}"""
```

Key rule: **never pass full conversation history to a tool call**. Slice the state. A classification step gets the extracted text and the taxonomy—nothing about the upstream OCR prompt or the downstream database schema. This keeps token usage predictable and prevents context contamination.

## Handling the "It Worked Yesterday" Problem

Models drift. Prompts that worked in January fail in March. My defense:

1. **Golden set evals** — 50 representative inputs with expected outputs. Run nightly via GitHub Actions. If pass rate drops below 92%, the deploy blocks.
2. **Shadow mode** — New prompt versions run alongside production, writing to a separate table. I compare outputs manually for 48 hours before cutting over.
3. **Versioned prompts in code** — Prompts live in `prompts/v3_classify.py`, not in a database. Git history = audit trail.

## One Honest Limitation

This architecture adds **~40% more code** compared to a naive LangChain chain. You're writing orchestration logic, schema definitions, eval harnesses, and deployment pipelines. For a two-step workflow that runs once a day? Overkill. Use a simple script.

But once you have **three or more steps, external dependencies, or a requirement to explain *why* a decision was made**—the structure pays for itself in debuggability. My team spends 80% less time on "why did the agent do that?" tickets.

## The Checklist Before You Deploy

- [ ] Every tool call has a timeout and max retries defined
- [ ] Structured output schemas live in version control
- [ ] Golden set eval runs on every PR
- [ ] Cost per run is measured and alerted (> 2x baseline = page)
- [ ] Human approval steps are idempotent and auditable
- [ ] Rollback is one click (Temporal: `temporal workflow terminate` + redeploy previous image)

---

If you're building your first agent workflow, start with Temporal's Python SDK and a single workflow definition. Add the verifier layer second. The planner layer only when you have genuine branching logic. Complexity earns its keep—don't prepay for it.

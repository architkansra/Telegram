# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I spent six months last year debugging a pipeline that looked perfect on paper. Three agents passing context back and forth, each with a specialized prompt, connected by a simple orchestrator. In testing it handled 90% of cases. In production it hallucinated customer names, dropped critical constraints, and cost $400 in API calls before I caught it.

Here's what I learned building pipelines that survive contact with real data.

## The Architecture That Held Up

My current production pipeline processes about 2,000 requests daily across three distinct workflows. The structure:

**Router Agent** (GPT-4o-mini, 0.1 temperature)
- Classifies incoming requests into 12 categories
- Extracts structured metadata: urgency, domain, required tools
- Outputs JSON only — no conversational filler
- Cost: ~$0.002 per classification

**Specialist Agents** (GPT-4o, 0.3 temperature)
- One per domain: billing, technical, account, integrations
- Each has 15-20 few-shot examples in the system prompt
- Tools: read-only database access, knowledge base search, webhook triggers
- Average 2.3 tool calls per request

**Validator Agent** (GPT-4o-mini, 0 temperature)
- Checks specialist output against hard constraints
- Verifies: no PII in responses, required fields present, tone guidelines met
- Rejects ~3% of outputs for revision
- Single retry loop max — prevents infinite correction cycles

**Aggregator** (deterministic code, not an LLM)
- Merges validated outputs
- Formats final response
- Logs everything to ClickHouse for audit trail

## The Prompt Pattern That Reduced Hallucination 80%

Every specialist agent uses this exact structure:

```
You are a [DOMAIN] specialist. You have access to [TOOLS].

Constraints:
- Never invent account numbers, transaction IDs, or policy details
- If tool returns empty, say "I couldn't find that information" — never guess
- Maximum 3 sentences before first tool call
- Output format: { "response": "...", "confidence": 0.XX, "escalate": boolean }

Examples:
[15 real examples from production logs, including 3 failure cases]
```

The failure cases in the examples matter more than the successes. I include cases where the agent previously hallucinated a refund policy, and show the corrected version. This pattern cut hallucination from ~12% to ~2.5% on my evaluation set.

## Tool Design: The Hidden Lever

Agents fail when tools return noise. My rules:

1. **Tools return structured data only** — no markdown, no explanations. A billing lookup returns `{"status": "active", "plan": "pro", "renewal": "2025-03-15"}` or `{"error": "not_found"}`.

2. **Tools enforce permissions** — the agent never decides what data it can see. The tool layer checks the request context against the user's scope.

3. **Tools have latency budgets** — 2 second max. If a database query runs longer, the tool returns a timeout error and the agent escalates. This prevents the pipeline from hanging on slow queries.

4. **Idempotency keys on every mutating tool** — if the pipeline retries, you don't double-charge or double-send.

## Evaluation: The Part Everyone Skips

I run 500 held-out examples nightly through the full pipeline. Metrics I track:

- **Task completion rate**: 94.2% (target >93%)
- **Hallucination rate**: 2.1% (target <3%)
- **Escalation rate**: 8.7% (target 5-10%)
- **Average latency**: 3.2 seconds (target <5s)
- **Cost per request**: $0.018 (target <$0.025)

When any metric drifts, the pipeline alerts me. Last month the billing specialist's hallucination rate crept to 4.1% — turned out a new subscription tier wasn't in the few-shot examples. Added three examples, back to 2.3%.

## The Honest Trade-off

**This architecture requires maintaining 47 distinct prompts and 23 tool definitions.** Every product change touches 3-5 prompts. Every new feature needs new examples. I spend roughly 6 hours per week on prompt maintenance alone.

If you're building one or two workflows, this is overkill. A single well-prompted agent with good tools handles most use cases. Pipelines pay off when you have: distinct domains requiring different expertise, hard compliance constraints, or enough volume that marginal quality improvements compound.

## What I'd Build Differently

If starting over, I'd invest earlier in **synthetic evaluation generation**. I now use a separate "adversarial agent" that generates edge cases from production logs — malformed inputs, ambiguous requests, adversarial injections. It produces ~200 new test cases weekly. Catches regressions before users do.

The pipeline isn't magic. It's prompt engineering with version control, tooling with contracts, and evaluation that runs while you sleep.## Quick Start Checklist

- [ ] Define 3-5 distinct domains — if you can't cleanly separate them, don't pipeline yet
- [ ] Build one tool per external system — wrap every API, database, webhook
- [ ] Write 15 examples per specialist — include 3 failure cases
- [ ] Set up nightly eval on 500+ held-out cases
- [ ] Add adversarial generation after 30 days of production logs
- [ ] Budget 6 hours/week for prompt maintenance per 10 workflows

The pipeline runs. The prompts are versioned. The eval catches drift. That's the whole system.

# Agent pipelines

# Agent Pipelines: A Practical Blueprint for Chaining AI Agents That Actually Ship

I learned the hard way that an “agent” is not a magic worker you point at a problem and hope. It is one step in a system. The system is the product. When people say an AI agent failed, they usually mean the pipeline around it failed: bad inputs, fuzzy handoffs, no validation, no retry policy, no human checkpoint, and no way to see where the wheels came off.

An agent pipeline is a sequence of bounded steps where one or more model-driven agents retrieve context, make a decision, call tools, produce an artifact, and pass that artifact to the next step with explicit contracts. Think less “autonomous employee,” more “assembly line with judgment at each station.”

This is the setup I use when the work is too broad for one prompt but too structured for open-ended autonomy.

## Start with the job, not the agent count

Before naming a single framework, write the pipeline as a plain-English flow:

1. Intake: receive a request, ticket, document, lead, invoice, transcript, or code change.
2. Classify: decide what kind of job this is and whether it should enter the pipeline at all.
3. Gather: pull only the context needed for this job.
4. Plan: produce a short execution plan with assumptions.
5. Execute: call tools, draft output, transform data, or run checks.
6. Validate: test the output against rules, schemas, or evidence.
7. Repair: fix failures within a strict retry budget.
8. Route: send to a human, a system of record, or the next automated step.
9. Log: store inputs, outputs, decisions, cost, latency, and outcome.

If you cannot draw those boxes on a whiteboard, you do not have an agent pipeline yet. You have a hopeful prompt.

A good first version usually has three agents, not twelve: a classifier/extractor, a worker/drafter, and a critic/validator. More agents feel sophisticated in demos and become expensive in production.

## Define contracts between steps

The difference between a fragile demo and a dependable pipeline is the handoff. Each step should output structured data, not vibes.

For example, an intake step might produce:

```json
{
  "request_type": "refund_request",
  "customer_tier": "pro",
  "amount": 184.5,
  "currency": "USD",
  "evidence_found": ["order_id", "invoice_pdf"],
  "missing": [],
  "confidence": 0.86
}
```

The next step should not parse a paragraph to discover that. It should receive a typed object, validate it against a schema, and reject it early if required fields are absent. I use JSON Schema, Pydantic, Zod, or protobuf-style contracts depending on the stack. The specific tool matters less than the discipline: no unvalidated free text crossing a boundary.

Set explicit confidence thresholds. If confidence is below 0.75 on a high-impact field, route to a human or request missing evidence instead of guessing. For low-risk fields, a threshold around 0.6 may be acceptable. Tune these numbers against labeled examples rather than intuition.

## Keep agents narrow

Give each agent one job and a constrained toolset. A research agent gets search and retrieval tools. A writing agent gets drafting tools and no ability to send email. A finance agent can read invoices but cannot approve payouts. A code agent can propose a patch but not merge it without checks.

Narrow agents are easier to test, cheaper to run, and safer to audit. Broad agents are flexible in the same way a Swiss Army knife is flexible: technically capable, rarely the right instrument for a precise cut.

A useful rule: if an agent needs more than five tools, split it or stage the tools by phase. During planning, expose read-only tools. During execution, expose only the tools required for the chosen plan. During review, expose validators and diffs.

## Build the pipeline around failure, not success

Most demos show the happy path. Production is mostly edge cases wearing a name tag.

Design for these failures explicitly:

- Missing input: ask for it or stop cleanly.
- Conflicting evidence: surface the conflict, do not average it away.
- Tool timeout: retry with backoff, then route to fallback.
- Schema invalid: repair once or twice, then quarantine.
- Low confidence: escalate.
- Policy hit: refuse the action and log the reason.
- Partial completion: save progress and resume rather than starting over.

I cap automatic retries at two for most steps. After that, the marginal value of another attempt drops while the risk of compounding a bad assumption rises. For expensive or irreversible actions, I use zero autonomous retries and a mandatory human checkpoint.

Use idempotency keys for side effects. If the pipeline sends a web

# Agent pipelines

# How I Build Agent Pipelines That Actually Finish Jobs

I stopped trusting single agents the day one confidently emailed a customer a 40% discount that nobody approved. Since then I run everything through pipelines: small, specialized agents chained together with hard checkpoints between them. The difference is night and day. A single agent tries to do research, decide, act, and self-check in one breath. A pipeline makes each of those a separate job with its own pass/fail gate, and the result is boring in the best way — work that finishes correctly instead of work that finishes fast.

## What I Mean by "Agent Pipeline"

An agent pipeline is a fixed sequence of narrow agents where the output of one becomes the structured input of the next. Not a swarm that argues until consensus. Not a loop that wanders. A line. My simplest production pipeline has four agents and runs in about 90 seconds end to end:

1. **Extractor** — pulls structured fields from raw input (email, PDF, form).
2. **Validator** — checks fields against rules and known data; rejects anything ambiguous.
3. **Decider** — picks the action using only validated fields.
4. **Executor** — performs the action and writes a receipt.

Each agent has one system prompt, one tool set, and one job. None of them know the full pipeline exists. That ignorance is a feature: it stops an agent from "helpfully" skipping steps.

## The Contract Between Stages

The thing that makes or breaks a pipeline is the handoff format. I use a small JSON schema as the contract between stages, and I validate it strictly before passing it on. No free-text summaries. If the Extractor returns a field that isn't in the schema, the Validator refuses the payload and the run stops. That single rule eliminated roughly 70% of the silent failures I used to see.

A typical contract looks like this:

```json
{
  "source_id": "string, required",
  "amount": "number, required, >= 0",
  "currency": "enum [USD, EUR, GBP]",
  "intent": "enum [refund, renewal, inquiry]"
}
```

The schema is versioned in a plain text file alongside the prompts. When I change a field, I bump the version and update every agent that touches it. Tedious, but it means I can replay old runs months later and get the same behavior.

## My Working Blueprint

Here is the skeleton I reuse for most pipelines. It is deliberately boring.

- **Stage 1 — Normalize.** Convert whatever arrived (email body, scanned document, webhook) into one canonical text plus metadata. No decisions here.
- **Stage 2 — Extract.** Pull only the fields the schema asks for. If a field is missing, return `null` and a confidence score, never a guess.
- **Stage 3 — Validate.** Check against business rules: known customer, valid amount range, allowed currency. Reject with a reason code.
- **Stage 4 — Decide.** Given validated fields only, choose an action from a closed list. No open-ended "what should we do?"
- **Stage 5 — Execute.** Call the real API (billing system, CRM, email sender). Write an idempotency key so retries don't double-charge.
- **Stage 6 — Audit.** Log inputs, outputs, and the chosen action. This is the only stage allowed to see the whole run.

Six stages for a job that used to be "one smart agent." It sounds heavy. In practice the extra stages add about 30 seconds and cost roughly $0.04 per run at current model prices, which is trivial next to the cost of one bad customer-facing mistake.

## Tooling I Actually Use

I am not married to a framework. I have built this same shape in three stacks:

- **LangChain / LangGraph** when I want visual debugging and built-in state graphs. Good for complex branching.
- **CrewAI** when the stages genuinely need different personas and I want declarative role definitions.
- **Plain Python with direct API calls** when the pipeline is stable and I want zero framework churn. This is where most of my production code lives now.

The framework matters less than the contract. I have migrated a pipeline between two of these stacks in an afternoon because the handoff schemas stayed identical. If your pipeline cannot survive a framework swap, it is too coupled to the framework.

## A Concrete Example: Refund Triage

Take an incoming refund request. The pipeline does this:

1. Normalize the email into sender, subject, body, attachments.
2. Extract `customer_email`, `order_id`, `reason`, `requested_amount`.
3. Validate: does the order exist, is the requester the account owner, is the amount within policy (I allow auto-refunds up to $75)?
4. Decide: auto-approve under $75, escalate $75–$500, deny above $500 or policy violations.
5. Execute: issue refund via billing API or create a ticket in the support queue.
6. Audit: store the full trace.

The Decider never sees the email. It sees `{"amount": 42.00, "reason": "damaged", "validated": true}`. It cannot be sweet-talked by a well-written complaint, and it cannot hallucinate an order number because it never had access to free text.

## Where Pipelines Break (and the Honest Trade-off)

Pipelines fail in two predictable ways, and you should plan for both.

**Error cascades.** A small extraction mistake becomes a confident wrong action three stages later. My mitigation: strict validation gates and a "stop on any low confidence" rule. If the Extractor's confidence is below 0.85, the run halts and a human gets the payload. That costs me maybe 8% of runs needing manual review, but it is the difference between "mostly right" and "trustworthy."

**Latency and cost creep.** Six stages times five retries each is a

# Agent pipelines

# How I Build Agent Pipelines That Don't Fall Apart

I build agent pipelines for boring operational work: triage, extraction, routing, and follow-up drafting. The useful ones are not “one giant prompt with tools.” They are small chains of specialized steps where each step has a narrow job, a strict output shape, and a clear failure path.

My default shape is six stages:

1. Intake and normalization
2. Classification or routing
3. Retrieval or tool use
4. Drafting or transformation
5. Verification
6. Escalation or delivery

That is enough structure for most business workflows. Beyond six stages, I usually find duplicated reasoning, hidden latency, and a pipeline that is harder to debug than the problem it solves.

## A Concrete Example: Support Ticket Triage

Imagine a pipeline that reads a new support ticket, classifies urgency, finds relevant policy text, drafts a response, and decides whether a human should review it.

### Stage 1: Intake

I normalize the input before any model sees it. That means trimming whitespace, stripping signatures, removing quoted email chains, and hashing the cleaned body for deduplication.

Output schema:

```json
{
  "ticket_id": "string",
  "subject": "string",
  "body_clean": "string",
  "customer_tier": "free | pro | enterprise",
  "attachments_count": "integer"
}
```

I keep this stage deterministic. No model here.

### Stage 2: Classifier

The classifier gets only the cleaned subject and body. It returns one of four labels:

- `billing`
- `technical`
- `account_access`
- `other`

I also ask for a confidence score from 0.0 to 1.0. If confidence is below 0.75, the pipeline routes to `other` and flags the ticket for human review.

I use a short prompt with three examples per label. More examples usually helped less than better examples. My eval set has 150 labeled tickets, and I want at least 92% accuracy before I trust the classifier in production.

### Stage 3: Retrieval

For `billing` and `account_access`, I retrieve policy snippets from a vector store. For `technical`, I retrieve from a troubleshooting knowledge base. I limit retrieval to five chunks and reject chunks below a similarity threshold of 0.72.

This stage is where many pipelines waste money. I do not retrieve for every ticket. If the classifier says `other`, I skip retrieval and go straight to escalation.

### Stage 4: Draft

The draft step receives:

- original ticket
- classification label
- confidence
- retrieved snippets
- customer tier

It produces a reply draft, not a final answer. I force JSON output:

```json
{
  "reply_draft": "string",
  "needs_human_review": "boolean",
  "review_reason": "string | null",
  "cited_chunk_ids": ["string"]
}
```

The draft model is instructed to cite only retrieved chunk IDs. If it cites something not in the retrieved set, the verifier fails the run.

### Stage 5: Verifier

The verifier checks four things:

1. Required fields exist and match the schema.
2. The draft does not promise refunds, credits, or account changes unless the retrieved snippets explicitly support it.
3. The tone is neutral and contains no internal system language.
4. Every cited chunk ID exists in the retrieved set.

I run the verifier as a separate model call with a checklist-style prompt. It returns `pass`, `fail`, or `needs_review`, plus a one-sentence reason.

If the verifier fails, I retry the draft once with the verifier’s reason appended. After one retry, I stop and escalate.

### Stage 6: Escalation or Delivery

If `needs_human_review` is true, or the verifier fails twice, the ticket goes to a human queue with the draft attached as a suggestion. Otherwise, the draft is posted as a pending reply for an agent to send.

## Guardrails That Actually Matter

These are the guardrails I add before I worry about clever prompting:

- **Schema validation on every model output.** I validate with Pydantic or JSON Schema. If parsing fails, I retry once, then escalate.
- **Idempotency keys.** Every run gets a deterministic key based on ticket ID and pipeline version. If the same key runs twice, the second run returns the stored result.
- **Timeouts per stage.** I set a 10-second timeout for retrieval and 2

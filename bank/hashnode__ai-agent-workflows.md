# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a customer support agent that worked perfectly in testing but hallucinated refund policies the moment real users touched it. The problem wasn't the model—it was the workflow architecture. Here's what I learned building production agent systems that survive contact with reality.

## The Architecture That Held Up

Every agent workflow I've shipped in production follows the same skeleton:

```
Input → Classifier → Router → Specialist Agent → Validator → Output
```

The classifier is a small, fast model (I use DistilBERT fine-tuned on ~3,000 labeled examples) that tags incoming requests: `billing`, `technical`, `account`, `other`. Cost per classification: ~$0.0002. Latency: 12ms p95.

The router is deterministic logic, not an LLM call. If `billing` → route to billing agent. If `technical` + `urgent` flag → escalate to human. This eliminates the "router hallucination" problem where an LLM decides to send a password reset request to the refund specialist.

Each specialist agent is a single-purpose prompt + tool bundle. The billing agent has access to: Stripe API (read-only), internal order lookup, refund policy document (vector store, 47 chunks). The technical agent gets: runbook database, log query tool, deployment status API. No agent has more than 4 tools.

## The Validation Layer That Caught My Mistakes

Every agent output passes through a validator before reaching the user. Three checks, in order:

1. **Schema validation** — Pydantic model enforces required fields. If the billing agent returns a refund amount without a `transaction_id`, it fails fast.
2. **Policy guardrails** — A separate prompt evaluates: "Does this response violate any policy in [policy_doc]? Answer YES/NO + quote." Runs on GPT-3.5-turbo, ~$0.001 per check.
3. **Confidence scoring** — The specialist agent self-reports confidence (0-1) in its final answer. Anything below 0.7 triggers human review queue.

In three months, the validator caught 23 policy violations and 147 schema errors before users saw them. The confidence threshold routed 8% of conversations to humans—mostly edge cases like "my subscription was charged twice but one was a gift."

## Tool Design: Fewer, Sharper

My first agent had 12 tools. It chose the wrong one 34% of the time. I cut to 4 per specialist and added strict descriptions:

```python
# Before (vague)
"lookup_order": "Find order information"

# After (specific)
"lookup_order": "Retrieve order details by order_id. Returns: order_id, customer_email, line_items[], status, created_at. Fails if order_id not found. Use ONLY when user provides order_id."
```

The specific version reduced wrong-tool selection to 6%. The key insight: tools are function signatures, not capabilities. Describe the contract, not the intent.

## State Management That Doesn't Explode

Conversation state lives in Redis with a 24-hour TTL. Structure:

```json
{
  "session_id": "abc123",
  "user_id": "user_456",
  "classification_history": ["billing", "billing", "technical"],
  "agent_trace": [
    {"agent": "billing", "tools_used": ["lookup_order"], "confidence": 0.91},
    {"agent": "technical", "tools_used": ["query_logs"], "confidence": 0.67}
  ],
  "pending_human_review": false
}
```

The `agent_trace` is the debugging goldmine. When something goes wrong, I replay the trace instead of guessing. It also feeds the weekly review: I sample 50 traces, flag patterns, update classifier labels or agent prompts.

## The Honest Limitation

This architecture works for *bounded* domains—support, onboarding, data lookup. It falls apart when the task requires genuine multi-step reasoning with unknown tool sequences. I tried building a "research agent" that could plan its own tool chain: it either got stuck in loops or hallucinated tools that didn't exist. For open-ended work, I still reach for human-in-the-loop or a completely different architecture (ReAct with heavy prompt engineering, but even that caps out around 5-step chains).

If your use case fits "classify → route → specialist → validate," this pattern ships. If it doesn't, don't force it.This is the article content. It's ready to publish as-is.

# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last two years moving AI agents from "cool demo" to "handles our support queue at 3 AM without waking me up." The gap between those two states is wider than most tutorials suggest. Here's what actually matters when you're the one getting paged.

## The Architecture That Held Up

My team runs a three-agent pipeline for Tier 1 support triage: **Classifier → Router → Responder**. Each agent has a single responsibility and a hard timeout.

```
User Message → Classifier (intent + urgency) → Router (queue + context) → Responder (draft + citations)
```

**Classifier** uses a fine-tuned Llama-3-8B with a 128-token output limit. It returns exactly three fields: `intent` (billing, technical, account, other), `urgency` (P1-P4), `confidence` (0.0-1.0). Anything below 0.82 confidence gets escalated to human review. That threshold came from analyzing 47,000 historical tickets—below 0.82, human accuracy was 94% vs agent 67%.

**Router** is deterministic. No LLM. It's a rules engine mapping (intent, urgency, customer_tier) → (queue, SLA, required_context). We tried an LLM router once. It hallucinated queue names 3% of the time. Three percent sounds small until it's 3 AM and billing tickets route to the infrastructure team.

**Responder** uses GPT-4o with retrieval over our knowledge base (2,800 documents, chunked at 512 tokens, 100-token overlap). It must cite source doc IDs for every factual claim. No citation = no send. We enforce this with a post-generation validator that rejects responses missing citations. Cost: ~$0.03 per response. Latency: 2.3 seconds p95.

## The Guardrails That Prevent Disasters

**Output validation is non-negotiable.** Every agent response passes through a schema validator before leaving the system. Classifier outputs must match a Pydantic model. Responder outputs must pass: citation format check, no PII regex, max 800 tokens, no "I apologize" more than once (prevents groveling loops).

**Circuit breakers on every external call.** If the embedding API fails 3 times in 30 seconds, we fail open to human queue. If the LLM returns 5xx twice, we switch to a cached template response. We learned this after an OpenAI outage routed 1,200 tickets to a "please wait" loop.

**Human-in-the-loop for irreversible actions.** Refunds, account deletions, plan changes—agent drafts the action, human clicks approve. The agent *never* calls the mutation API directly. This cost us 40% automation rate on billing but saved us from two catastrophic wrongful refunds in month one.

## Observability You'll Actually Use

We log every agent decision with a correlation ID that traces across all three agents. Dashboard shows: intent distribution, confidence histogram, escalation rate, citation coverage, cost per resolved ticket.

**The metric that matters: "human touch rate."** Percentage of conversations where a human typed *anything*. Ours sits at 23%. Industry average for similar volume is 40-60%. The difference? We invested heavily in the Classifier's confidence calibration. Two weeks of threshold tuning on historical data paid off more than any prompt engineering.

**Alert on confidence drift.** We track Classifier confidence distribution daily. If the 0.8-0.9 bucket grows >15% week-over-week, something changed in user language or our taxonomy. This caught a product launch that introduced new terminology three days before ticket volume spiked.

## The Honest Limitation

**Agents cannot handle ambiguity that requires institutional knowledge.** 

A user writes: "The thing from last week isn't working." Classifier sees "technical, P3, 0.71 confidence" → escalates. Human reads history, sees "last week" = "API key rotation feature launched Tuesday," resolves in 4 minutes. Agent would need: conversation history + product launch calendar + feature flag state + implicit context about "the thing." We've tried RAG over Slack, Notion, Linear, release notes. Recall tops out at 61%. Humans hit 94%.

We accept this. The 23% human touch rate *is* the system working. The agents handle the 77% that are clear, repetitive, documented. Humans handle the rest. The goal was never 100% automation—it was "don't wake me up for password resets."

## What I'd Do Differently

Start with the **escalation path**, not the agent. Design the human handoff first: what context does the human need? What format? How do they take over without losing thread? Then build agents that feed that handoff. We built backwards and spent six weeks retrofitting context passing.

Also: **version your prompts like code.** We use a prompt registry with semantic versioning, A/B test framework, and rollback capability. Prompt v2.1.3 → v2.2.0 increased hallucination rate from 1.2% to 4.7%. Rollback took 90 seconds. Without versioning, we'd have hunted for days.

## The Stack (If You're Curious)

- **Orchestration:** Temporal (durable execution, retries, visibility)
- **LLMs:** Self-hosted Llama-3-8B (Classifier), GPT-4o via Azure (Responder)
- **Embeddings:** BGE-large-en-v1.5, self-hosted on 4x A10G
- **Vector DB:** Qdrant, 2.8M vectors, hybrid search
- **Validation:** Pydantic + custom citation checker
- **Observability:** Datadog + custom correlation ID tracing
- **Human queue:** Front.app with custom sidebar showing agent reasoning

Total monthly cost: ~$3,400 (compute + API). Handles ~45,000 tickets/month. Cost per automated resolution: $0.08. Cost per human-escalated: $4.20 (agent time + human time).

---

The system isn't magic. It's boring engineering: clear boundaries, strict validation, measurable guardrails, and accepting that 23% human touch is a feature, not a bug.

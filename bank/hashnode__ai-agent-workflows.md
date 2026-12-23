# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year trying to get a multi-agent system to reliably process customer support tickets. The first three versions failed silently in production. The fourth one has handled 47,000 tickets with a 94% resolution rate. Here's what changed.

## The Architecture That Worked

**Orchestrator → Specialist → Verifier → Human-in-the-loop**

That's the four-layer pattern. Not five. Not three. Four.

The orchestrator receives the incoming ticket, classifies intent (billing, technical, account, refund), and routes to exactly one specialist agent. Each specialist has a narrow domain: billing knows Stripe webhooks and proration logic; technical knows our API error codes and Redis cache invalidation patterns; account knows OAuth flows and GDPR deletion procedures.

The verifier runs after the specialist produces a response. It checks: does the response actually answer the question? Are there hallucinated API endpoints? Does it reference the correct ticket context? If confidence drops below 0.87, it escalates to a human with a summary and suggested reply.

## Concrete Tool Choices

**Orchestrator:** LangGraph with a custom state machine. I tried AutoGen first — too much chatter between agents, token costs exploded. LangGraph's deterministic routing cut our token usage by 63%.

**Specialists:** Each is a fine-tuned Llama-3-70B on 2,000 labeled examples per domain. We use vLLM with continuous batching. Latency p99: 1.2 seconds per specialist call.

**Verifier:** A separate 7B model trained on 15,000 (response, label) pairs where label ∈ {accurate, partial, hallucinated, unsafe}. It outputs a confidence score and flags specific spans.

**Human queue:** Retool internal tool. Shows ticket, agent response, verifier flags, and one-click "approve/edit/reject" buttons. Average human review time: 47 seconds.

## The Numbers That Matter

| Metric | Before Agents | After v4 |
|--------|--------------|----------|
| Median first response | 4.2 hours | 3.1 minutes |
| Human touches per ticket | 1.0 | 0.18 |
| Cost per resolution | $12.40 | $0.31 |
| CSAT | 78% | 89% |

The cost number assumes $0.0008/1K tokens on our self-hosted GPUs. Your mileage varies wildly with API pricing.

## What Broke Along the Way

**Version 1:** Single agent with all tools. It hallucinated refund policies 23% of the time because the context window drowned in irrelevant documentation.

**Version 2:** Two agents (router + executor). The router misclassified 31% of billing tickets as "account" because the training data was imbalanced. Fixed by oversampling the minority classes and adding a confidence threshold — if router confidence < 0.82, default to human.

**Version 3:** Added the verifier but no human fallback. Verifier false negatives (missing hallucinations) caused 3 customer-facing errors in week one. Added the human-in-the-loop layer and set the escalation threshold conservatively.

## The Honest Limitation

This architecture works because our support domain is **bounded and repetitive**. 87% of tickets fall into 12 intent categories with well-documented procedures.

If your domain requires genuine reasoning — debugging novel distributed systems failures, negotiating custom enterprise contracts, handling legal threats — this pattern degrades fast. The verifier can't reliably judge correctness when there's no ground truth. We still route those to senior engineers directly.

## One Practical Takeaway

Start with the verifier. Build a small evaluation set (500 examples) of real agent outputs labeled by your best humans. Train a classifier. Measure its precision/recall on a holdout set. Only then build the specialists to feed it. The verifier is your quality gate — everything else is just plumbing.

# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last eighteen months moving AI agents from "cool demo" to "handles our customer support tier-1 queue." The gap is wider than most tutorials suggest. Here's what I learned the hard way.

## The Architecture That Held Up

My production system runs on three layers:

**Orchestration layer**: LangGraph (not LangChain — the graph-based state machine handles loops, retries, and human-in-the-loop checkpoints natively). Each agent is a node. Edges carry structured state, not loose strings.

**Execution layer**: A pool of eight workers on Fly.io machines (2 vCPU, 4GB RAM each). They pull from a Redis queue. Average task latency: 2.3 seconds end-to-end for a typical support resolution.

**Observability layer**: LangSmith for traces, custom Postgres tables for business metrics (resolution rate, escalation rate, cost per ticket).

## Concrete Patterns That Survived Contact With Reality

### 1. Explicit State Schemas, Not Implicit Context

Every agent receives and returns a typed Pydantic model. No "stuff context into the prompt and hope." Example:

```python
class SupportTicketState(BaseModel):
    ticket_id: str
    customer_tier: Literal["free", "pro", "enterprise"]
    conversation_history: list[Message]
    classified_intent: Intent | None = None
    retrieved_docs: list[Doc] = []
    proposed_action: Action | None = None
    requires_human: bool = False
    retry_count: int = 0
```

The graph validates state at every edge. If an agent hallucinates a field, the run fails fast — before it reaches a customer.

### 2. Retrieval With Guardrails

RAG is where most agents drift. My pattern:

- **Hybrid search**: BM25 + dense vectors (pgvector, cosine > 0.78 threshold)
- **Rerank**: Cross-encoder (bge-reranker-base) on top 20 → keep top 5
- **Citation enforcement**: Every claim in the final answer must map to a doc ID. A post-generation validator strips unsupported sentences.

Cost: ~$0.003 per ticket in embedding + rerank calls. Worth it — hallucination-driven escalations dropped from 12% to under 2%.

### 3. Tool Calls With Idempotency Keys

Agents call external APIs (refunds, subscription changes, webhook triggers). Every tool invocation gets a deterministic idempotency key: `sha256(ticket_id + tool_name + args_json)`. The tool executor checks Redis before calling. If the key exists, it returns the cached result.

This survived a webhook retry storm when our payment provider went flaky for four hours. Zero duplicate refunds.

### 4. Human-in-the-Loop as a First-Class Transition

Not an afterthought. The graph has an explicit `human_review` node. When `requires_human=True`, the run pauses, writes state to Postgres, and notifies our support leads via Slack (with a "Approve / Edit / Reject" Block Kit message). Their response resumes the graph.

Median human response time: 4 minutes. 73% of escalations get approved as-is. The rest get edited — usually tone adjustments.

## The Numbers That Matter

| Metric | Value |
|--------|-------|
| Tickets fully automated | 68% |
| Avg. cost per automated ticket | $0.047 |
| Avg. cost per human-escalated ticket | $3.20 |
| Customer satisfaction (automated) | 4.2 / 5 |
| Customer satisfaction (human) | 4.6 / 5 |
| P95 latency (automated) | 4.1s |
| P95 latency (with human) | 6m 20s |

## One Honest Limitation

**The system degrades silently when the knowledge base is stale.**

We update docs weekly. But product changes ship daily. When an agent confidently cites a deprecated API parameter, the citation validator *passes* — the doc exists, the quote matches — but the answer is wrong. We catch this via a nightly eval set (200 golden Q&A pairs) that flags drift. But there's a 24-hour window where customers get confident wrong answers.

No architecture fix I've found solves this without a human reviewing every doc change. If you have one, I'm genuinely curious.

## What I'd Build Differently

1. **Eval-driven development from day one**. I added the golden set at month six. Should have been week one.
2. **Separate "reasoning" and "action" models**. Currently using GPT-4o for both. A smaller model (Haiku, 3.5 Sonnet) for planning + a cheaper model for tool calls would cut cost ~40% with negligible quality loss.
3. **Explicit "I don't know" training**. Fine-tuned a small classifier on "answerable vs. escalate" — 94% accuracy. Should have done this before the first LLM call.

## Tools Worth the Money

- **LangSmith** ($0.50/seat/day): Debugging graph runs visually pays for itself in one incident.
- **pgvector + pg_cron**: Nightly re-embedding, zero infra.
- **Fly.io Machines**: Cold start ~300ms, scale to zero, predictable pricing.
- **bge-reranker-base** (local, via Ollama): No API latency, no per-call cost.

---

The stack isn't magic. It's boring engineering: typed state, idempotency, observability, and a nightly eval that wakes you up when things drift. The LLM is just one component — and not the hardest one to get right.

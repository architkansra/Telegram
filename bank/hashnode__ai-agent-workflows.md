# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years moving AI agents from "cool demo" to "handles customer support tickets at 3 AM without waking me up." The gap between those states is wider than most tutorials suggest. Here's what I've learned the hard way.

## The Architecture That Survives Contact with Reality

Most agent frameworks push you toward a single monolithic loop: plan → act → observe → repeat. That works for blog posts. It fails when your agent needs to process a refund, check inventory, email a vendor, and update a CRM—all while the user waits.

What works: **explicit state machines with human-in-the-loop checkpoints.**

```
User Request → Classify Intent → Route to Specialist Agent → 
Execute with Tool Calls → Validate Output → 
[Human Review if confidence < 0.85] → 
Commit or Rollback → Notify User
```

Each box above is a separate, testable component. The classifier is a fine-tuned 7B model (costs $0.0002 per request). The specialist agents are single-purpose: one handles refunds, one handles inventory, one handles CRM updates. They share nothing but a structured context object.

## Tool Design: The Difference Between "Works" and "Debuggable"

Early on, I gave agents generic tools like `search_database(query: string)`. The agent would hallucinate column names, join wrong tables, and return 50,000 rows.

Now every tool has:
- **Strict input schema** (Zod, validated before execution)
- **Deterministic output shape** (always returns `{ data: T, metadata: { rowCount, executionMs, source } }`)
- **Idempotency keys** for any write operation
- **Explicit failure modes** documented in the tool description

Example tool signature:
```typescript
interface RefundToolInput {
  orderId: string;           // UUID, validated
  amountCents: number;       // positive integer, max order total
  reasonCode: 'damaged' | 'wrong_item' | 'late' | 'other';
  idempotencyKey: string;    // client-generated, prevents double-charge
}
```

The agent doesn't "decide" the schema. The schema *constrains* the agent. This eliminates an entire class of runtime errors.

## Memory That Doesn't Explode

Naive conversation history grows unbounded. At 100+ turns, context window pressure forces the model to forget the original request.

My pattern: **three-tier memory with explicit summarization.**

| Tier | Retention | Trigger | Storage |
|------|-----------|---------|---------|
| Working | Last 8 turns | Always | In-context |
| Episodic | Session summary | Every 10 turns or tool error | Vector DB (pinecone) |
| Semantic | User preferences, facts | Explicit extraction | Postgres + embeddings |

The summarization agent runs asynchronously. It receives the last 20 turns and outputs:
```json
{
  "userGoal": "Refund order #8842 for damaged item",
  "actionsTaken": ["verified order", "initiated refund", "emailed label"],
  "pending": ["awaiting carrier pickup scan"],
  "constraints": ["user prefers email updates, not SMS"]
}
```

This fits in 300 tokens. The main agent only sees working memory + the latest summary.

## Evaluation: You Cannot Ship Without It

I run three eval suites before any deploy:

1. **Unit evals** (per tool): 50 golden inputs → expected outputs. Runs in CI. Must pass 100%.
2. **Trajectory evals** (per specialist): 200 real user sessions (anonymized). Compare agent action sequence vs. human expert. Target: ≥92% action match.
3. **End-to-end evals** (full workflow): 50 complex multi-step scenarios. Human grades outcome: success / partial / fail. Target: ≤3% fail rate.

The trajectory evals caught a bug where the refund agent would *approve* a refund but forget to *trigger* the payment processor webhook. Unit tests passed. Only the full trajectory revealed it.

## The Honest Trade-off

**This architecture adds latency.** A simple refund that took 2 seconds with a monolithic prompt now takes 8-12 seconds: classifier (200ms) → specialist (3s) → tool calls (2-4s) → validator (500ms) → summarizer (async, 1s).

For customer-facing chat, that's noticeable. I mitigate it with:
- Streaming partial responses ("I've verified your order, now processing the refund...")
- Parallel tool execution where independent
- Caching classifier results for repeat intents

But I cannot eliminate it. If your use case demands sub-3-second responses for complex multi-system actions, this pattern won't fit. You'll need a more tightly coupled, less observable architecture—and you'll pay for it in debugging time later.

## What I'd Build Next

If I started over, I'd invest earlier in:
- **Structured logging with trace IDs** spanning all agents and tools (OpenTelemetry)
- **A/B testing framework** for prompt variations (currently manual)
- **Automated regression detection** on trajectory evals (currently manual review)

The agents that survive production aren't the smartest. They're the ones you can inspect, replay, and fix when they inevitably break at 3 AM.

# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months building agent systems that failed in production. The pattern was always the same: impressive demos, catastrophic edge cases. Here's what I learned the hard way.

## The Architecture That Works

My current stack: LangGraph for orchestration, PostgreSQL for state persistence, and a custom evaluation harness that runs before every deploy.

```
User Request → Classifier → Planner → Tool Executor → Critic → Response
                    ↓
              State Store (PostgreSQL)
```

The classifier routes to one of four planners: `research`, `code`, `analysis`, or `creative`. Each planner has its own tool budget—research gets 15 tool calls, code gets 8, analysis gets 12, creative gets 20. Hard limits prevent runaway loops.

## Concrete Numbers From Production

- **147** distinct tool definitions across the system
- **3.2s** median latency for single-agent tasks
- **18.7s** median for multi-agent workflows (3+ agents)
- **0.8%** hallucination rate on grounded tasks (measured against 2,000 eval cases)
- **$0.034** average cost per completed workflow (GPT-4o-mini for planning, Haiku for execution)

The cost number matters. I tried GPT-4o for everything—$2.40 per workflow. Swapping planners to 4o-mini cut costs 98% with negligible quality drop on structured tasks.

## The Evaluation Harness

Every PR runs 500 test cases before merge. Three categories:

1. **Golden paths** (200 cases) — expected happy flows
2. **Adversarial** (150 cases) — prompt injections, tool misuse, infinite loops
3. **Regression** (150 cases) — previous production failures

Failures block merge. I learned this after a "minor" prompt tweak broke date parsing for European users—cost me three hours of debugging.

## State Management That Survives Restarts

Every agent step writes to PostgreSQL with this schema:

```sql
CREATE TABLE agent_state (
    workflow_id UUID PRIMARY KEY,
    current_node VARCHAR(64),
    context JSONB,
    tool_history JSONB,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);
```

The `context` blob carries everything: user preferences, retrieved documents, intermediate calculations. On restart, the workflow resumes from `current_node` with full context. I've recovered 40+ hour research runs after spot instance termination.

## The Honest Limitation

**Parallel agent coordination still feels brittle.**

I have a `research` workflow that spawns three sub-agents: one searches academic papers, one queries internal docs, one hits web search. They write findings to shared context. But when sub-agent B needs sub-agent A's result to formulate its next query, I either block (slow) or race (inconsistent). LangGraph's `Send` API helps but doesn't solve the fundamental tension: coordination overhead vs. consistency.

Current workaround: sequential phases with explicit handoffs. It works but feels like admitting defeat.

## What I'd Build Next

A proper message bus between agents with durable queues, not shared memory. Something like Temporal but designed for LLM workflows—retries, timeouts, visibility into which agent is stuck and why. The current "hope the context blob is right" approach doesn't scale past ~5 agents.

---

*Running this in production since January. Happy to share the eval harness code if there's interest.*

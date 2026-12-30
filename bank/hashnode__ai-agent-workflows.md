# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I've spent the last year moving AI agents from "cool demo" to "production workload." The gap is wider than most tutorials suggest. Here's what actually works.

## The Architecture That Held Up

My current stack: LangGraph for orchestration, PostgreSQL for state persistence, and a small fleet of specialized agents that each do one thing well. No monolithic "super agent" that tries to reason its way through everything.

```
User Request → Router Agent → Specialist Agents → Aggregator → Response
                    ↓
            State Store (PostgreSQL)
```

The router classifies intent and extracts parameters. Specialists execute. The aggregator stitches results. State lives in Postgres so I can inspect, replay, and debug any run.

## Concrete Agent Definitions

**Router Agent** — 200 lines of Python. Uses a structured output schema with Pydantic. Returns `{intent: str, confidence: float, params: dict, required_agents: list[str]}`. Confidence threshold at 0.85; below that it escalates to human review queue.

**Research Agent** — Wraps Tavily API with a 3-retry exponential backoff. Caches results in Redis for 24 hours with a `source_url` + `content_hash` key. Returns structured findings with citations. Cost: ~$0.02 per query.

**Code Agent** — Runs in a gVisor sandbox. Gets a spec, writes code, executes tests, returns diff. Timeout: 120 seconds. If tests fail, it gets the error trace and retries up to 3 times. I learned the hard way that giving it internet access adds 40% latency and 0% quality.

**Summarization Agent** — Single prompt, temperature 0.1, max 150 tokens. Feeds the aggregator. Boring but reliable.

## The State Machine That Prevents Loops

LangGraph's checkpointing saves every node transition. I added a custom `max_iterations` field per workflow type. Research workflows: 5 iterations. Code workflows: 3. If exceeded, the graph terminates with `status: "max_iterations_exceeded"` and the run ID gets flagged for review.

This killed the infinite loops that plagued early versions. Before this, one stuck agent could burn $50 in API calls before I noticed.

## Observability That Paid For Itself

Every run writes to a `workflow_runs` table:

```sql
CREATE TABLE workflow_runs (
    id UUID PRIMARY KEY,
    workflow_type VARCHAR(50),
    status VARCHAR(20),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    total_tokens INT,
    total_cost_usd NUMERIC(10,4),
    error_message TEXT,
    state_json JSONB
);
```

I built a 50-line internal dashboard (Streamlit, deployed on Fly.io) that shows:
- Success rate by workflow type (target: >95%)
- P95 latency per agent
- Cost per successful run
- Error categories with drill-down to raw state

Last month this caught a Tavily API degradation 2 hours before users noticed. The research agent's latency jumped from 1.2s to 8.4s. Dashboard alert fired. I switched to a fallback provider.

## The Honest Trade-off

**This architecture requires maintaining infrastructure.** PostgreSQL, Redis, gVisor sandboxes, the dashboard, alerting. If you're a solo founder or small team without DevOps bandwidth, the operational tax is real. I spend ~3 hours/week on agent infrastructure maintenance — schema migrations, sandbox updates, cost optimization, log rotation.

For a team of 2-3 engineers shipping AI features, it's worth it. For a solo builder validating an idea, start with a simpler synchronous chain and migrate when the pain is proven.

## What I'd Build Next

1. **Human-in-the-loop checkpoints** — Currently only the router escalates. I want specialists to pause for approval on high-stakes actions (deployments, payments, deletions).

2. **Agent-to-agent negotiation** — Right now the aggregator is passive. Let specialists propose alternatives and negotiate constraints before finalizing.

3. **Automated prompt optimization** — Log every prompt/response pair, score outcomes, suggest prompt improvements weekly. The data's there; just need the pipeline.

---

The agents that ship aren't the smartest. They're the ones with guardrails, observability, and a human who wakes up when the dashboard turns red.

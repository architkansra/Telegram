# AI agent workflows

# Building AI Agent Workflows That Actually Work in Production

I've spent the last eighteen months moving AI agents from "cool demo" to "handles our support triage without me checking it every morning." Here's what I learned the hard way.

## The Architecture That Survived Contact With Reality

My production setup runs on three layers:

**Orchestration layer**: LangGraph (not LangChain — the graph-based state machine handles loops and retries without the callback hell). I run it on a single `c6i.2xlarge` instance handling ~400 agent runs/day. Cost: ~$180/month including the PostgreSQL checkpoint store.

**Model layer**: Claude 3.5 Sonnet for planning and tool-use steps, GPT-4o-mini for classification and extraction. I route based on task complexity — a simple "categorize this ticket" call costs $0.0003, a multi-step research task runs $0.12–$0.40. Monthly model spend averages $340.

**Tool layer**: Twelve custom tools wrapped in a shared schema. Each tool has a JSON schema, a 30-second timeout, and a retry policy (exponential backoff, max 2 retries). The most critical: `search_internal_docs` (wraps our Elasticsearch cluster), `query_customer_db` (read-only Postgres replica), and `create_linear_ticket` (our escalation path).

## A Concrete Workflow: Support Triage Agent

Here's the actual graph structure for our highest-volume agent:

```
ENTRY → classify_intent → [billing, technical, account, spam]
         ↓
    route_to_specialist → specialist_agent → needs_human?
         ↓                              ↓
    resolve_and_log              escalate_to_linear
```

**`classify_intent`** uses GPT-4o-mini with a 12-example few-shot prompt. Accuracy: 94% on our eval set (500 labeled tickets). The 6% failure mode is almost always "billing vs account" ambiguity — I added a clarification sub-agent that asks one follow-up question via Slack, which bumps accuracy to 98.5%.

**`specialist_agent`** is where the complexity lives. The technical specialist has access to 7 tools and runs a ReAct loop with a hard cap of 8 iterations. I learned the hard way that without the iteration cap, a confused agent burns $12 in API calls on a single ticket. The cap forces escalation instead.

**State persistence**: Every node writes to Postgres via LangGraph's checkpointing. If the instance dies mid-run, the agent resumes from the last completed node. This saved us during a 4-minute AWS AZ blip last quarter — zero lost tickets.

## The Evaluation Framework I Wish I'd Built First

Don't run agents in production without this. I run three eval tiers:

**Unit evals** (run on every PR): 50 test cases per agent node. Checks: tool call schema validity, output format compliance, latency < 3s p95. Runs in GitHub Actions, adds 3 minutes to CI.

**Integration evals** (nightly): 200 end-to-end scenarios using recorded real tickets (PII-scrubbed). Measures: resolution rate, escalation rate, cost per run, hallucination rate via LLM-as-judge. Current numbers: 73% auto-resolved, 19% escalated, 8% failed (retryable).

**Shadow mode** (continuous): New agent versions run alongside production on 5% of traffic, writing results to a comparison table but not taking action. I promote when shadow resolution rate ≥ production - 2% AND cost ≤ production + 15%.

## The Limitation Nobody Talks About

**Context window fragmentation kills multi-step agents.**

Even with 200k context, a 6-step agent that calls tools, receives 15k-token responses, and accumulates history hits effective limits around step 4. The model starts "forgetting" the original user request or tool schemas. My workaround: a `summarize_history` node that runs every 3 steps, condensing prior turns to 500 tokens while preserving tool results and decisions. It adds ~$0.02 and 800ms per run but prevents the silent degradation that's impossible to catch in evals.

I've tried hierarchical memory, vector retrieval of past steps, and structured scratchpads. Summarization is the only one that consistently works without adding more failure modes.

## Operational Details That Matter

**Observability**: Every agent run emits a structured JSON log with `run_id`, `node_name`, `duration_ms`, `tokens_in`, `tokens_out`, `tool_calls`, `error`. I pipe this to ClickHouse. Dashboard alerts: p95 latency > 10s, error rate > 2%, cost per run > $0.50.

**Secrets management**: Tool credentials live in AWS Secrets Manager. The agent runtime pulls them at startup and caches for 1 hour. Rotation happens via Lambda — zero downtime.

**Human-in-the-loop**: Escalation creates a Linear ticket with the full agent transcript, classified intent, tools attempted, and a "suggested next action" field. Our support team resolves these in median 12 minutes. The agent learns from these via a monthly fine-tuning job on the classification head (not the full model — too expensive).

## What I'd Build Differently

If I started over, I'd use **Temporal** for orchestration instead of LangGraph. The durability guarantees are stronger, the visibility into running workflows is better, and I wouldn't have built my own retry/dead-letter infrastructure. LangGraph is great for prototyping; Temporal is built for the "3 AM page because the agent stuck in a loop" reality.

---

*Running agents in production is 20% prompt engineering, 30% tool design, 50% boring infrastructure. The agents that survive are the ones where you treated the infrastructure seriously from day one.*

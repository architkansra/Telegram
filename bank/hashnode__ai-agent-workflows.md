# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I've spent the last year moving from "cool demo" to "production system" with AI agents. The gap is wider than most tutorials suggest. Here's what actually works.

## The Architecture That Held Up

My current stack: **LangGraph** for orchestration, **PostgreSQL** for state persistence, **Redis** for the message queue, and **OpenTelemetry** for observability. I tried LangChain's built-in agents first—they're fine for prototypes but the control flow gets messy fast when you need deterministic retries, human-in-the-loop checkpoints, and audit trails.

LangGraph's state machine approach means every transition is explicit. I can see exactly why an agent took a path, replay from any checkpoint, and inject human approval at specific nodes without rewriting the graph.

## Concrete Pattern: The Research-to-Report Pipeline

This is the workflow I run daily for client deliverables:

```
1. Planner Agent → breaks topic into 5-8 research questions
2. Research Agent (parallel) → each question gets a dedicated sub-agent with web search + document retrieval
3. Synthesis Agent → combines findings, flags contradictions, assigns confidence scores
4. Writer Agent → drafts sections with citations
5. Reviewer Agent → checks against style guide, factual consistency, citation format
6. Human Checkpoint → I approve or request revisions at section level
7. Publisher Agent → formats to Notion, PDF, and HTML simultaneously
```

**Numbers that matter:** 12-18 minutes end-to-end for a 3,000-word report. Cost averages $0.85-1.20 in API calls (GPT-4o for planning/writing, GPT-4o-mini for research sub-agents). The parallel research step is the biggest win—sequential would take 45+ minutes.

## State Management That Doesn't Leak

Early versions lost context between runs. Now every agent execution writes a **complete snapshot** to Postgres: input, output, tool calls, token counts, latency, model version, and a correlation ID linking parent/child agents.

```python
# Simplified checkpoint schema
class AgentCheckpoint(BaseModel):
    run_id: UUID
    agent_name: str
    step: int
    input_state: dict
    output_state: dict
    tool_calls: list[ToolCall]
    tokens_in: int
    tokens_out: int
    latency_ms: int
    model: str
    parent_run_id: UUID | None
```

This lets me debug a failed run from three weeks ago by replaying exactly what the model saw. It also enables **selective replay**—I can re-run just the Writer Agent with a revised prompt while keeping the Research Agent's output intact.

## The Retry Strategy That Prevents Cascading Failures

Agents fail differently than traditional services. A transient API error on step 3 shouldn't restart step 1. My rules:

| Failure Type | Retry Policy | Escalation |
|--------------|--------------|------------|
| Rate limit (429) | Exponential backoff, max 3 retries | Queue for later batch |
| Context window exceeded | Truncate oldest messages, retry once | Flag for human splitting |
| Tool timeout (30s) | Retry with simplified prompt, max 2 | Skip tool, continue with warning |
| Hallucination detected (reviewer) | Rewind to planner, new research branch | Human checkpoint required |

The key insight: **classify failures by recoverability**, not by HTTP status code. A 500 from the search API might be recoverable with a different query; a 200 with garbage data is not.

## Observability That Catches Drift

I track four metrics per agent type, alerting on 7-day rolling averages:

1. **Token efficiency** — output tokens / input tokens (should stay stable)
2. **Tool success rate** — successful calls / total calls (target >95%)
3. **Human intervention rate** — checkpoints requiring edits / total runs (target <15%)
4. **Cost per successful run** — rolling 30-day (alert if >20% increase)

When the Research Agent's tool success rate dropped from 97% to 89% last month, it was a search API deprecation—not a prompt issue. The alert caught it before quality degraded.

## The Honest Limitation

**Agents still can't reliably self-correct logical errors in multi-step reasoning.** If the Planner Agent misses a critical research question, the Research Agents execute perfectly on the wrong plan. The Reviewer Agent catches factual errors but not structural omissions.

My workaround: a **mandatory human checkpoint after planning** for any deliverable over 2,000 words or with legal/financial implications. It adds 5-10 minutes but prevents expensive re-runs. I've tried automated "critic" agents to review the plan—they catch formatting issues but consistently miss domain-specific gaps.

## What I'm Testing Next

- **Persistent memory across runs** using vector storage of past decisions (not just RAG on documents)
- **Dynamic agent spawning** where the planner creates specialized sub-agents based on topic complexity
- **Cost-aware routing** that switches models mid-workflow based on task difficulty scores

The stack is stable enough that I'm not rewriting orchestration monthly anymore. That's the real milestone.

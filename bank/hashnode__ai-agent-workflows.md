# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years moving AI agents from notebook experiments into systems that handle real traffic. The gap between "it works on my machine" and "it handles 10,000 requests a day without hallucinating a refund policy" is wider than most tutorials suggest.

## The Architecture That Survived Contact with Reality

My production setup centers on three principles: deterministic orchestration, explicit state management, and ruthless observability.

**Orchestration layer:** I use LangGraph (not LangChain's older chains) because its state graph model forces me to define every transition explicitly. Each node is a pure function: input state → output state. No hidden context, no magic. A typical graph has 8-12 nodes for a moderately complex task like "research a topic and draft a blog post."

**State schema:** I define a Pydantic model for the entire workflow state upfront. Every field is typed, every field has a default. This catches bugs at graph-compile time that would otherwise surface at 3 AM in production.

```python
class ResearchState(BaseModel):
    topic: str
    search_queries: list[str] = []
    raw_results: list[SearchResult] = []
    synthesized_notes: str = ""
    outline: Outline | None = None
    draft: str = ""
    revision_count: int = 0
    errors: list[str] = []
```

**Tool calling:** I wrap every external call (search API, browser, database) in a retryable function with a 30-second timeout and exactly three retries with exponential backoff. The agent never calls tools directly—tools are nodes in the graph. This means I can swap SerpAPI for Tavily or add a cache layer without touching the reasoning logic.

## The Prompt Strategy That Reduced Hallucinations by 73%

I measured this. Across 2,000 workflow runs, structured prompting with few-shot examples cut hallucinated citations from 31% to 8%.

**System prompt template (abridged):**

```
You are a research agent. Your job: given a topic, produce a factual outline with citations.

Rules:
1. Every claim in your outline must have a source citation in [n] format
2. If you cannot verify a claim, omit it
3. Use only the provided search results
4. Output valid JSON matching the Outline schema

Examples:
[3 few-shot examples with correct citation format]
```

The key insight: few-shot examples must show *corrections*. One example shows the model catching its own hallucination and removing the unsupported claim. This teaches the pattern better than positive examples alone.

**Temperature:** 0.1 for research nodes, 0.7 for drafting nodes. I learned this the hard way after a 0.7 research node invented a non-existent AWS service.

## Human-in-the-Loop Without the Bottleneck

Full automation is a myth for anything user-facing. My compromise: automated execution with checkpoints at irreversible actions.

**Checkpoint types:**
- **Pre-publish:** Any content going to a CMS or email list pauses for 30-second review
- **Financial:** Refunds, credits, billing changes require explicit approval
- **External write:** Database mutations, API posts, file deletions

Implementation: the graph yields a `Checkpoint` object instead of continuing. A tiny FastAPI endpoint receives the approval, updates the state with `approved: true`, and resumes the graph from that node. Average human review time: 47 seconds. The system processes 200+ workflows daily with one part-time reviewer.

## Observability That Actually Helps Debug

LangSmith (or any OpenTelemetry-compatible tracer) is non-negotiable. I instrument:

1. **Every node input/output** — full state snapshots
2. **Token usage per node** — caught a runaway loop burning $400 in one afternoon
3. **Tool latency percentiles** — p95 > 10s triggers an alert
4. **Error categorization** — `retryable` vs `fatal` vs `human_review`

The dashboard I actually use daily: a simple table showing workflow ID, status, current node, token cost, and latency. Fancy traces are for postmortems. The table is for operations.

## The Honest Trade-off

**This architecture adds 40-60% latency overhead** compared to a single LLM call with tools. A research+draft workflow that takes 12 seconds in a naive implementation takes 18-22 seconds here. The graph compilation, state validation, checkpoint serialization, and tracing all add up.

For batch jobs, I accept it. For user-facing chat, I don't use this pattern—I use a simpler ReAct loop with a 3-tool limit. The workflow architecture is for *reliability-critical* tasks where "it mostly works" isn't good enough.

## What I'd Build Differently Next Time

I'd invest earlier in a **local evaluation harness**. I have 200+ golden-set examples now, but for the first six months I relied on vibe checks. A pytest suite that runs the full graph against fixtures and asserts on output schema + key facts would have caught three production regressions before users saw them.

The harness doesn't need to be fancy. Mine is 150 lines of pytest + a JSONL file of (input, expected_partial_output) pairs. Runs in CI on every push.

---

*If you're building agent workflows, start with the state schema. Everything else follows from there.*

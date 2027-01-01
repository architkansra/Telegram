# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months building agent-based systems for a logistics company before I realized most of my complexity was self-inflicted. Here's what I'd tell my past self.

## The Problem I Kept Solving Wrong

My first agent workflow looked like this: a planner agent decomposed tasks, a researcher agent gathered data, a writer agent drafted responses, and a critic agent reviewed everything. Clean architecture. Beautiful diagrams. 

It failed in production because the planner hallucinated subtask dependencies, the researcher returned stale API docs, and the critic couldn't distinguish "factually wrong" from "stylistically different." The system worked great on happy-path examples. Real requests exposed every seam.

## What Actually Works: Constrained, Observable Loops

The workflow that replaced it has three properties:

**1. Single-responsibility agents with hard output schemas**

```python
# Before: "Research the topic and return findings"
# After:
class ResearchOutput(BaseModel):
    sources: List[Source]  # URL, title, excerpt, access_date
    key_facts: List[Fact]  # claim, confidence, source_id
    gaps: List[str]        # specific questions unanswered
```

The researcher *must* return this structure. No free text. If it can't populate `key_facts` with confidence scores, it fails and the workflow retries with a narrower query.

**2. Explicit handoff contracts between agents**

The planner doesn't say "research competitors." It emits:

```json
{
  "task_id": "comp-analysis-001",
  "agent": "researcher",
  "params": {
    "queries": ["[competitor] pricing 2024", "[competitor] API rate limits"],
    "required_sources": 3,
    "max_age_days": 30
  },
  "success_criteria": "key_facts length >= 5, all confidence >= 0.7"
}
```

The researcher either satisfies the contract or returns a structured failure the planner can reason about.

**3. Human-in-the-loop at decision boundaries, not every step**

I built a simple review UI using Streamlit. When the critic agent flags `confidence < 0.8` on any fact, the workflow pauses. A human sees the claim, the source excerpt, and the agent's reasoning. They approve, reject, or edit. The corrected fact feeds back into the context for downstream agents.

This cut hallucination-driven errors by ~87% in our eval set (200 production-like requests).

## The Tooling That Survived Contact With Reality

**LangGraph** for workflow orchestration. Not because it's perfect—the state management API still feels clunky—but because cycles, retries, and checkpointing are first-class. I can inspect the exact state at any node, replay from a checkpoint, and inject human input mid-flow.

**Pydantic v2** for every agent input/output. Validation errors become structured retry signals instead of parsing nightmares.

**LangSmith** (or any trace collector) for observability. I need to see: what did the planner emit? What did the researcher actually query? Which source did the critic reject? Without traces, debugging multi-agent flows is guesswork.

**A local eval harness**. Not a benchmark suite. A JSONL file of 50 real requests with expected outputs. Run it after every prompt change. The harness catches regressions before they hit staging.

## A Concrete Pattern: The "Research → Synthesize → Verify" Loop

This pattern handles 70% of our agent workloads:

```
Planner → Researcher → Synthesizer → Critic → (Human Review?) → Final Output
                    ↑_______________|
                          retry
```

**Planner**: Receives user request + context. Emits 1-3 research tasks with success criteria. Temperature 0.1.

**Researcher**: Executes queries against internal docs, web search, API specs. Returns structured facts with citations. Retries up to 2x with refined queries if criteria unmet.

**Synthesizer**: Takes *only* the verified facts. Drafts response. No external access. Temperature 0.3.

**Critic**: Checks every claim against the fact list. Flags unsupported assertions, contradictions, missing caveats. Outputs structured issues.

**Human Review**: Only if critic finds issues above threshold. Otherwise auto-approves.

**Key detail**: The researcher *cannot* see the synthesizer's draft. The critic *cannot* see the planner's reasoning. Information flow is deliberately restricted. This prevents error cascade.

## Numbers From Production

- **Avg workflow latency**: 12-18 seconds (3-4 agent calls + 1-2 retries)
- **Human review rate**: 23% of requests (down from 100% in v1)
- **Fact hallucination rate**: <2% on eval set (measured by critic + human audit)
- **Cost per workflow**: $0.08-$0.15 (GPT-4o for planner/synthesizer, 3.5-turbo for researcher/critic)
- **Prompt iterations to stability**: ~15 per agent role

## The Limitation I Don't Have a Clean Fix For

**Context window pressure on the synthesizer.**

When the researcher returns 50+ facts across 15 sources, the synthesizer loses track of nuance. It conflates similar claims, drops qualifiers, or invents transitions. 

Mitigations I've tried:
- Chunk facts by topic, run multiple synthesizer calls, then merge (adds latency, merge agent introduces its own errors)
- RAG over the fact set with a "retrieve relevant facts for this section" step (helps but adds another agent)
- Hard token budget per fact category (forces planner to be selective, but planner isn't great at predicting what's needed)

The honest answer: I still manually tune the planner's `max_facts_per_category` parameter per use case. There's no general solution that doesn't trade off something else.

## What I'd Build Next

A **critic-first workflow**. Instead of generating then verifying, the critic defines the verification criteria *before* the synthesizer writes. The synthesizer then produces output + a self-assessment against those criteria. Early experiments show 40% fewer critic rejections.

But that's for next quarter. The current loop ships. It's observable. It fails loudly. Humans only intervene where judgment matters. That's the bar.

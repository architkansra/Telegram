# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging agent loops that ran for hours and produced nothing useful. The breakthrough wasn't a better model—it was treating agents like unreliable contractors who need tight contracts, not smart employees who need autonomy.

Here's what works in production.

## The Architecture That Survives Contact With Reality

**Single agent, single responsibility.** Every agent in my pipeline does exactly one thing: research, plan, write, review, or publish. No "research and write" agents. No "plan and execute" agents. When something breaks, I know exactly which contractor failed.

My current stack:
- **Orchestrator**: LangGraph (state machine, not chain)
- **Research agent**: Perplexity API + custom search tools
- **Planning agent**: GPT-4o with structured output (JSON schema)
- **Writing agent**: Claude 3.5 Sonnet with few-shot examples
- **Review agent**: GPT-4o-mini with rubric-based scoring
- **Human gate**: Slack approval before publish

Total latency for a 2,000-word article: ~4 minutes. Cost: ~$0.85.

## The Contract System

Each agent receives and returns typed data structures. No free-form text between agents.

```python
# Research output schema
class ResearchBrief(BaseModel):
    key_points: List[str]
    sources: List[Source]
    gaps: List[str]
    confidence: float  # 0-1

# Planning output schema  
class ArticlePlan(BaseModel):
    headline: str
    angle: str
    sections: List[Section]
    word_count_target: int
    tone: Literal["analytical", "conversational", "authoritative"]
```

The confidence score on research output is the circuit breaker. Below 0.7, the workflow pauses for human intervention. This single threshold eliminated 80% of hallucinated articles.

## The Review Rubric That Catches What Tests Miss

Unit tests verify syntax. The review agent verifies *substance*.

```python
REVIEW_RUBRIC = {
    "accuracy": "All claims backed by cited sources from research brief",
    "structure": "Follows plan sections exactly, no additions/deletions",
    "tone": "Matches specified tone consistently",
    "completeness": "Addresses all key_points from research brief",
    "readability": "Flesch-Kincaid grade level 8-10",
    "self_contained": "No references to 'above/below' or 'this article'"
}
```

Each criterion gets a 1-5 score. Weighted average below 3.5 triggers rewrite. The "self_contained" rule caught a bug where the writing agent kept referencing "as mentioned earlier" in sections that got reordered.

## The Loop That Doesn't Spiral

Agents retry. But unbounded retries burn budget and time.

```python
MAX_RETRIES = 2
RETRY_BACKOFF = 30  # seconds

async def run_with_retry(agent, input_data, validator):
    for attempt in range(MAX_RETRIES + 1):
        result = await agent.execute(input_data)
        validation = validator(result)
        if validation.passed:
            return result
        if attempt < MAX_RETRIES:
            input_data = inject_feedback(input_data, validation.errors)
            await asyncio.sleep(RETRY_BACKOFF)
    raise WorkflowError(f"Agent failed after {MAX_RETRIES} retries")
```

The `inject_feedback` function adds the validator's specific errors to the next prompt. Not "try again"—exactly what failed and why.

Two retries. That's it. After that, human takes over. My logs show 94% succeed on first pass, 5% on second, 1% on third. The 0.06% that need human review are the weird edge cases no prompt engineering fixes.

## State Management That Doesn't Leak

LangGraph's checkpointing saves every node's input/output. I added a `run_id` that propagates through the entire workflow. When something breaks at 2 AM, I query:

```sql
SELECT * FROM workflow_runs 
WHERE run_id = 'abc-123' 
ORDER BY step_order;
```

I see every agent's raw input, raw output, validation result, and latency. Debugging a failed publish takes 30 seconds instead of 30 minutes.

## The Honest Limitation

**This architecture fails on open-ended creative work.**

If you need "write something interesting about AI," the planner produces generic outlines, the writer produces competent but soulless prose, and the reviewer passes it because nothing is *wrong*. The system optimizes for *correct execution of a spec*, not *creative surprise*.

For newsletters, documentation, case studies, SEO content—anything with a clear brief—it ships. For thought leadership, opinion pieces, or anything requiring a genuine point of view, I still write the first draft myself.

## What I'd Build Next

A "critic" agent that runs *before* the planner. Feed it the topic and target audience. Have it generate three distinct angles with reasoning. Human picks one. Then the planner executes that specific angle.

Currently the planner generates its own angle. Sometimes it picks the obvious one. A separate critic step would force divergence before convergence.

---

**The stack in one line**: LangGraph orchestrating specialized agents with typed contracts, rubric-based review, bounded retries, and full observability. Ships reliable content at $0.85/article. Doesn't do creativity.

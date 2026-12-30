# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that was supposed to automate our code review pipeline. The architecture looked beautiful on the whiteboard: a planner agent, a reviewer agent, a tester agent, all communicating through a message bus. In production, it hallucinated file paths, got stuck in loops, and cost $400 in API calls before I killed it.

Here's what I rebuilt, and what actually works.

## The Architecture That Survived

**Single orchestrator, specialized workers.** Not a swarm. One controller agent holds the plan, tracks state, and delegates atomic tasks to stateless workers. Workers don't talk to each other. They receive a prompt, return structured JSON, and die.

```
User Request → Orchestrator → Task Queue → Worker Pool → Results → Orchestrator → Response
```

The orchestrator is the only agent with memory. It maintains a scratchpad (JSON file, ~2KB max) with: original request, completed steps, current step, accumulated context. Every worker invocation reads this scratchpad fresh.

**Why this beats peer-to-peer:** Debugging is deterministic. When something breaks, I check the orchestrator's log and the single worker output that failed. No distributed tracing nightmare.

## Concrete Tool Choices

**Orchestrator:** LangGraph (not LangChain). The state graph API forces explicit transitions. I define nodes as Python functions, edges as conditions. The visualizer catches dead ends before deployment.

**Workers:** Instructor + Pydantic. Every worker returns a validated schema. Example:

```python
class CodeReviewOutput(BaseModel):
    files_changed: List[str]
    issues: List[Issue]
    approved: bool
    summary: str  # max 200 chars
```

If the LLM returns invalid JSON, Instructor retries twice with the validation error appended to the prompt. Third failure raises, orchestrator marks step failed, escalates to human.

**Model routing:** Simple heuristic. Orchestrator uses Claude 3.5 Sonnet (planning, synthesis). Workers use GPT-4o-mini (classification, extraction, formatting). Cost per workflow: ~$0.03 average, max $0.12 for complex refactors.

## The Prompt Pattern That Works

Every worker prompt follows this structure:

```
ROLE: You are a [specific role]. Your only job is [one sentence].

CONTEXT: 
- Original request: {scratchpad.original_request}
- Completed: {scratchpad.completed_steps}
- Current input: {task_specific_input}

CONSTRAINTS:
- Output ONLY valid JSON matching the schema
- No markdown, no explanations
- If uncertain, set confidence < 0.7 and flag for review

EXAMPLES:
[2-3 few-shot examples with real production data]
```

The examples are critical. I pull them from a SQLite database of 200+ verified input/output pairs. Workers with examples hit 94% schema compliance. Without: 67%.

## State Management Details

The scratchpad lives in Redis with a 30-minute TTL. Key format: `workflow:{session_id}`. Structure:

```json
{
  "request": "Add retry logic to payment service",
  "plan": ["analyze", "implement", "test", "document"],
  "completed": ["analyze"],
  "current": "implement",
  "context": {
    "analyze": {"files": ["payment.py", "retry.py"], "patterns": ["circuit_breaker", "exponential_backoff"]}
  },
  "budget_remaining_usd": 0.08
}
```

Budget tracking prevents runaway loops. Each worker call decrements. At $0.01 remaining, orchestrator forces "summarize and halt" mode.

## Failure Modes I Handle Explicitly

| Failure | Detection | Recovery |
|---------|-----------|----------|
| Worker schema violation | Instructor validation error | Retry 2x, then escalate |
| Orchestrator loop | Step repeats > 3 times | Force human handoff |
| Context overflow | Scratchpad > 2KB | Summarize older steps via LLM |
| Tool timeout | > 60s no response | Mark failed, try alternative worker |
| Hallucinated file | Path not in repo | Validator step catches pre-commit |

## The Honest Limitation

**This architecture fails on genuinely exploratory tasks.** If the problem requires "figure out what the problem is," the orchestrator can't plan what it doesn't understand. I've tried adding a "research" phase where workers browse the codebase and propose approaches. It works maybe 60% of the time. The other 40% produces plausible-sounding but useless plans.

For those cases, I fall back to a single long-context prompt with the entire relevant codebase (using Gemini 1.5 Pro's 1M context). Slower, more expensive ($0.50-2.00), but handles ambiguity. The multi-agent system handles the 80% of tasks that are well-defined: refactors, migrations, test generation, documentation updates.

## Measuring Success

Three metrics I track per workflow type:

1. **Human intervention rate** — Target < 10%. Currently 7% for refactors, 23% for new features.
2. **Cost per successful completion** — Target < $0.05. Currently $0.03 median.
3. **Time to first working output** — Target < 45s. Currently 38s p50, 82s p95.

The dashboard is a simple Grafana panel querying the same Redis keys. No fancy observability stack needed.

## What I'd Change Next

The prompt example database needs active curation. Currently I add examples manually when workers fail. A feedback loop where developers approve/reject worker outputs and those flow back into the example set would close the loop. That's the next sprint.

---

*Running this in production across 12 repositories, ~200 workflows/week. Code available at github.com/yourname/agent-workflows if you want the starter template.*

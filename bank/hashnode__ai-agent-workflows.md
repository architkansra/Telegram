# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I spent six months last year debugging a customer support agent that worked perfectly in testing but hallucinated refund policies the moment real users touched it. The problem wasn't the model—it was the workflow architecture. Here's what I learned building agent systems that survive contact with reality.

## The Architecture That Held Up

My production stack settled on three layers:

**Orchestration layer**: LangGraph (not LangChain's older executor). The state machine approach means I can pause, inspect, and resume execution at any node. Critical for debugging. I run it on a single `c5.2xlarge` instance handling ~400 concurrent sessions.

**Tool layer**: Each tool is a separate FastAPI service with its own timeout budget. The SQL query tool gets 3 seconds. The web search tool gets 8. The document retrieval tool gets 5. If a tool exceeds its budget, the orchestrator catches it and routes to a fallback response—never lets the agent hang.

**Evaluation layer**: A separate pipeline that replays 200 real conversations nightly against the current prompt version. Catches regressions before users do.

## Concrete Patterns That Work

### 1. Explicit State Machines Over Free-Form Reasoning

Instead of letting the agent "figure out" the next step, I define states explicitly:

```python
class SupportState(TypedDict):
    user_tier: Literal["free", "pro", "enterprise"]
    issue_category: Literal["billing", "technical", "account"]
    context_gathered: bool
    proposed_resolution: Optional[str]
    requires_approval: bool
```

The agent transitions between `GATHER_CONTEXT → CLASSIFY → PROPOSE_RESOLUTION → EXECUTE_OR_ESCALATE`. No open-ended "what should I do next?" prompts. This cut escalation errors by 67% in my metrics.

### 2. Tool Results as Structured Objects, Not Strings

Every tool returns a Pydantic model, never raw text. The SQL tool returns `QueryResult(rows: List[Dict], row_count: int, truncated: bool)`. The agent never has to parse "I found 3 results" from a string. This eliminated a whole class of parsing failures.

### 3. Human-in-the-Loop at Specific Gates

Not everything needs approval. Only these transitions require human sign-off:
- Refunds over $100
- Account deletions
- Policy exceptions

Everything else runs autonomously. The approval queue is a simple Slack integration with a 4-hour SLA. Agents wait at the gate—state persists in Redis with a 24-hour TTL.

### 4. Deterministic Fallbacks for Every Tool

Each tool has a `fallback_response` field in its schema. When the web search API returns 5xx, the agent doesn't retry endlessly—it reads the fallback: "I couldn't search right now, but here's what our docs say about [topic]." Users get an answer; logs capture the failure for review.

## The Numbers

- **Latency**: P95 at 2.3 seconds end-to-end (including tool calls)
- **Cost**: ~$0.018 per resolved conversation (GPT-4o-mini for routing, GPT-4o for complex reasoning)
- **Autonomous resolution rate**: 73% (up from 41% with the naive ReAct approach)
- **Hallucination rate on policy questions**: <0.8% (measured via nightly eval)

## One Honest Trade-off

**Debugging is significantly harder than traditional services.** When something goes wrong, I'm not reading a stack trace—I'm reconstructing a reasoning chain across 5-12 tool calls with non-deterministic model outputs. The nightly eval pipeline catches regressions, but *novel* failure modes still require manual conversation review. I spend ~3 hours/week reading transcripts. There's no Datadog equivalent that makes this easy yet.

## What I'd Build Differently

If I started over, I'd invest earlier in **session replay tooling**. Not just logs—a visual timeline showing state transitions, tool inputs/outputs, and model reasoning at each step. The current `langgraph debug` CLI helps but doesn't scale to team debugging. Building a custom replay UI would have paid for itself in the first month.

---

The workflow pattern that matters: **constrain the agent's freedom at architectural boundaries, not just in prompts.** State machines, structured tool contracts, and explicit approval gates give you reliability that prompt engineering alone never will.

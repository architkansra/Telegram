# AI agents

# The AI Agent Reality Check After Building 12 of Them

I've built 12 agents this year across LangChain, CrewAI, and raw function calling. Here's what actually works versus what the tutorials promise.

## The Stack That Survived Contact With Reality

**Orchestration**: CrewAI for multi-agent workflows, LangGraph for stateful single-agent loops. Skip AutoGen unless you enjoy debugging circular conversations.

**Memory**: Redis + pgvector for long-term. In-context window stuffing works until it doesn't—usually around 8k tokens of history.

**Tools**: Give agents 3-5 focused tools max. Every additional tool drops success rate ~15% in my testing. A web search + code execution + file read/write covers 80% of use cases.

## The Pattern That Actually Ships

```
Planner Agent → breaks task into steps
Executor Agent → runs one step, returns result
Critic Agent → validates output, requests revision if needed
Loop until Critic passes or max_iterations (I use 3)
```

This beats single-agent "do everything" prompts by ~40% on coding tasks. The critic catches hallucinated APIs the executor invents.

## Concrete Numbers From Production

- **Latency**: 15-45 seconds per task average (GPT-4o, 3-tool limit)
- **Cost**: $0.08-$0.35 per completed task
- **Success rate**: 73% fully autonomous, 91% with one human nudge
- **Failure mode**: Tool selection errors (picking search when code exec needed) — 60% of failures

## The Honest Limitation

Agents excel at *decomposition* and *iteration*. They suck at *judgment*—knowing when a solution is "good enough" versus "needs one more pass." I still review every PR an agent opens. The critic agent helps but generates false positives on style preferences.

## What I'd Tell My Past Self

Start with a single agent + 2 tools + explicit max_iterations. Add memory only when the task requires context across sessions. Add a second agent only when the first one consistently fails at a specific subtask type.

Most "agent systems" I see are just prompt chains in a trench coat. Build the simplest thing that could work, then add complexity only when you have a measured failure case.

---

*Currently testing: letting agents write their own tool descriptions. Early results suggest they over-document parameters humans never use.*

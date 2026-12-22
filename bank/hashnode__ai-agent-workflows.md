# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last year shipping agent-based systems that handle everything from automated code reviews to data pipeline monitoring. Most tutorials show you how to string together LLM calls with a few tools. Production teaches you that the hard parts aren't the LLM calls—they're state management, error recovery, and knowing when *not* to use an agent.

Here's what I've learned building workflows that run unattended for weeks.

## The Architecture That Survives Contact with Reality

I started with LangChain's `Runnable` interface, then migrated to LangGraph when I needed cyclic graphs and human-in-the-loop checkpoints. The difference isn't academic—LangGraph's state persistence let me recover from a crashed pod mid-workflow without duplicating work or losing context.

My typical graph structure:

```
Entry → Classify Intent → Route to Specialist Agent → Validate Output → [Human Review?] → Persist Result → Exit
```

Each node is a discrete, testable unit. The classifier uses a fine-tuned 7B model (cost: ~$0.0002 per classification) rather than GPT-4o ($0.005). The specialist agents are prompted with few-shot examples pulled from a vector store of 2,000+ historical decisions.

**Concrete numbers from my current pipeline:**
- 94.3% of tickets resolve without human escalation
- Median end-to-end latency: 12 seconds (p95: 47 seconds)
- Cost per resolved ticket: $0.034
- False positive rate on auto-approvals: 2.1% (tracked via weekly audit sample)

## State Management: The Hidden Complexity

The first version stored everything in the graph's state dict. By week three, I was hitting context window limits and debugging became a nightmare. I moved to a hybrid approach:

**Short-term state** (last 5 turns, tool results, current plan) → LangGraph's checkpointer (PostgreSQL backend)

**Long-term memory** (user preferences, project conventions, historical decisions) → Separate vector store with semantic search, injected at graph entry via a `context_builder` node

**Audit trail** (every decision, tool call, token count, latency) → Append-only table with structured JSONB columns

This separation means the graph stays fast, the context stays relevant, and I can reconstruct any decision path for compliance reviews.

## Error Recovery Patterns That Actually Work

Agents fail in predictable ways. I categorize and handle each differently:

| Failure Type | Detection | Recovery Strategy |
|--------------|-----------|-------------------|
| Tool timeout | `asyncio.wait_for` wrapper | Retry with exponential backoff (max 3), then escalate |
| Hallucinated tool call | Output validator schema check | Re-prompt with error message, max 2 retries |
| Context overflow | Token counter pre-check | Summarize history, drop oldest non-critical turns |
| Rate limit | HTTP 429 / provider error | Queue with Redis, resume when quota resets |
| Logical loop | Step counter > 15 | Force human review checkpoint |

The step counter is critical. Without it, a confused agent can burn $50 in API calls before anyone notices. I learned this the hard way.

## When to Skip the Agent Entirely

This is the limitation I wish more people talked about: **agents are expensive overkill for deterministic workflows.**

I replaced three agent-based pipelines with simple rule engines last quarter:
- PR label assignment based on file paths (regex + YAML config)
- Dependency update approvals (semver rules + test gate)
- Stale issue cleanup (cron + SQL query)

The rule engines cost $0.00 per execution, have zero latency variance, and are trivial to debug. The agents I kept handle genuinely ambiguous decisions: "Is this security finding a false positive given our codebase patterns?" or "Which refactoring approach minimizes risk for this legacy module?"

**Honest trade-off:** Every agent I add increases system complexity non-linearly. The debugging surface grows with the product of (agents × tools × state variables). I now require a written justification for each new agent, including a fallback rule-based alternative.

## Tooling Choices I Don't Regret

- **LangGraph** for orchestration (stateful, recoverable, observable)
- **Pydantic** for every tool input/output schema (catches 80% of hallucinations at validation time)
- **Redis Streams** for async task queue (durable, replayable, supports priority)
- **OpenTelemetry** + **LangSmith** for tracing (correlates LLM calls with business outcomes)
- **SQLite** for local development checkpointer (zero-config, matches Postgres behavior)

## Tooling Choices I'd Reconsider

- **Custom tool wrappers** around vendor SDKs. Just use the SDK directly and validate outputs. The abstraction layer became a maintenance burden when APIs changed.
- **Prompt templates in YAML files**. Moved to Python functions with type hints—easier to test, refactor, and version control.
- **Single massive system prompt**. Broke into composable prompt components injected per-node. Reduced token usage by ~35% and improved instruction following.

## The Metric That Matters

I don't track "agent accuracy" in isolation. I track **cost per correct decision** including human review time.

```
Total monthly cost (API + infra + human review minutes × hourly rate)
÷
Correct automated decisions + Correct human decisions on escalations
```

This forces honesty. An agent that's 90% accurate but escalates the hard 10% to a senior engineer costing $150/hr might be more expensive than a 75% accurate agent that escalates to a junior at $40/hr.

## What I'm Still Figuring Out

Multi-agent handoffs remain messy. When Agent A passes context to Agent B, subtle information loss occurs. I'm experimenting with a shared "workspace" object that both agents read/write, plus a mandatory summary step at each handoff. Early results show 18% fewer escalations, but the workspace schema migrations are becoming their own headache.

---

**Bottom line:** Build the simplest thing that works. Add agents only when you have a measurable ambiguity problem that rules can't solve. Instrument everything. And always, always have a non-agent fallback path.

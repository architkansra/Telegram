# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workflow (And Where They Still Fall Short)

I've been freelancing full-time for seven years. Two years ago, I started experimenting with AI agents—not chatbots, not copilots, but actual autonomous agents that can plan, execute, and iterate on tasks. Today they handle roughly 40% of my billable workflow. Here's the breakdown of what works, what doesn't, and the specific setup I use.

## The Agent Stack That Actually Works

**Primary: LangGraph + custom state machines**  
I built a wrapper around LangGraph that manages multi-step workflows with persistent state. Each agent type has a defined state schema, toolset, and escalation path. Not flashy, but reliable.

**Secondary: CrewAI for research-heavy tasks**  
When a client needs competitive analysis or technical deep-dives, I spin up a 3-agent crew: researcher → synthesizer → formatter. Takes 12–18 minutes end-to-end vs. 3–4 hours manually.

**Orchestration: n8n self-hosted**  
All agents trigger via webhook from n8n. I can chain them, add human-in-the-loop gates, and log everything to Postgres for audit trails. Costs me $12/month on a Hetzner VPS.

## What I Delegate (With Numbers)

| Task Type | Time Before | Time Now | Quality Delta |
|-----------|-------------|----------|---------------|
| API spec generation from requirements | 2.5 hrs | 22 min | ±5% (catches edge cases I miss) |
| Boilerplate project scaffolding | 45 min | 4 min | Identical |
| First-draft technical blog posts | 3 hrs | 35 min | -15% (needs voice pass) |
| Test suite generation for legacy code | 4 hrs | 55 min | +10% (better coverage) |
| Client status report compilation | 30 min | 3 min | Identical |

The 40% figure comes from toggling agent-assisted vs. manual tracking in my time logger (Toggl, tagged `#agent-assisted`) over the last 14 months.

## The Prompt Architecture That Prevents Hallucination

I don't use system prompts. I use **structured context injection**:

```yaml
# agent-context.yaml
project:
  id: "acme-api-v3"
  stack: ["FastAPI", "PostgreSQL", "Redis", "Celery"]
  conventions:
    - "async/await everywhere"
    - "pydantic v2 for all schemas"
    - "pytest + pytest-asyncio"
    - "type hints mandatory, mypy strict"
  existing_patterns:
    - "services/user_service.py:120-180"
    - "repositories/base.py"
constraints:
  - "no external dependencies without approval"
  - "max 200 lines per module"
  - "all public functions need docstrings"
```

Every agent invocation loads this YAML + relevant file slices (via `ast-grep` extraction) into the context window. The agent *cannot* see the full codebase—only what's relevant. This cut hallucinated imports by ~90%.

## The Human Gates I Still Enforce

Three non-negotiable checkpoints:

1. **Architecture decisions** — Agents propose; I approve. I've had agents suggest Redis for a 50-user app. Hard no.
2. **Client-facing deliverables** — Every document, email, or demo script gets my edit pass. Voice matters.
3. **Security-sensitive code** — Auth, payments, PII handling. I write or line-by-line review.

## The Honest Trade-off

**Debugging agent-generated code takes longer than debugging my own.**

When I write something, I hold the mental model. When an agent writes it, I have to reconstruct the model *from the code*. For complex async flows or recursive logic, that reconstruction cost exceeds the generation savings. I've started adding a `complexity_threshold` flag to my orchestrator—anything scoring >7/10 on cyclomatic complexity + async depth gets routed to me directly.

## One Concrete Workflow: New Feature Spec → PR

1. Client sends requirements (Slack/email)
2. n8n webhook triggers `spec-agent` with context YAML
3. Agent produces OpenAPI spec + acceptance criteria → posted to Linear
4. I review in Linear (5–15 min), approve or comment
5. On approval, `scaffold-agent` generates: route handlers, service stubs, repository methods, test files, migration
6. `test-agent` writes pytest cases covering happy path + 3 edge cases per endpoint
7. CI runs. Failures → `fix-agent` gets failure logs + relevant files, attempts patch (max 2 retries)
8. PR opens with summary, test results, and `review-checklist.md` for me
9. I merge or request changes

End-to-end: 40–70 minutes for a 5-endpoint feature. Manual: 3–5 hours.

## What I'd Tell My Past Self

Start with **one** agent doing **one** painful, repetitive task. Mine was test generation. Measure. Then add the next. Don't build a platform—build a solution to a specific time sink.

The agents haven't replaced my judgment. They've just stopped me from typing the same boilerplate for the 200th time. That's the win.

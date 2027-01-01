# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. Last year, I started delegating specific, repeatable tasks to AI agents—not chat prompts, but actual agents with memory, tool access, and defined workflows. They now handle roughly 40% of my billable hours. My clients don't know, and honestly, they don't need to. The work quality is the same or better.

Here's exactly how I set it up, what breaks, and where I still have to step in.

## The Architecture: Three Agents, One Orchestrator

I run three specialized agents through a local orchestrator (I use **LangGraph** with **LangChain**, self-hosted on a $40/month Hetzner VPS). Each agent has a narrow scope, persistent memory, and access to specific tools.

### Agent 1: Spec-to-Code (Frontend)
**Scope:** Convert Figma specs → React/TypeScript components with Tailwind
**Tools:** Figma API, file system, ESLint/Prettier, Storybook
**Memory:** Component library patterns, design token mappings, client-specific conventions

```python
# Simplified LangGraph node
def extract_spec(state):
    figma_file = figma_client.get_file(state["figma_url"])
    components = parse_figma_components(figma_file)
    return {"components": components, "design_tokens": extract_tokens(figma_file)}

def generate_component(state):
    for comp in state["components"]:
        code = llm.invoke(
            COMPONENT_PROMPT.format(
                spec=comp,
                tokens=state["design_tokens"],
                patterns=load_pattern_library(state["client_id"])
            )
        )
        write_file(f"src/components/{comp.name}.tsx", code)
        run_lint_and_format(f"src/components/{comp.name}.tsx")
```

**Output:** Production-ready components that pass our CI pipeline. I review ~15% of them—mostly complex state logic or accessibility edge cases.

### Agent 2: API Contract → Tests → Implementation
**Scope:** OpenAPI spec → contract tests → Express/FastAPI route handlers
**Tools:** Spectral (linting), Pact (contract testing), database migration CLI, Redis client
**Memory:** Existing route patterns, error handling conventions, auth middleware usage

This agent reduced our backend ticket cycle from 4 hours to 45 minutes for CRUD-heavy work. It writes the test first, watches it fail, then implements until green. I only intervene on business logic that isn't in the spec—permission checks, complex queries, third-party integrations.

### Agent 3: Documentation & Changelog Maintenance
**Scope:** Code changes → updated README, API docs, CHANGELOG.md, migration guides
**Tools:** Git diff analysis, conventional commits parser, MkDocs, GitHub API
**Memory:** Project glossary, versioning policy, breaking change patterns

This one runs on every merged PR. It's saved me ~6 hours/month of tedious writing. The output isn't perfect—sometimes it misses context about *why* a change matters—but it catches 90% of the mechanical updates.

## The Orchestrator: How They Talk to Each Other

The orchestrator isn't magic. It's a state machine with explicit handoffs:

```
PR opened → Spec-to-Code agent runs → creates branch → opens draft PR
           → API agent picks up related backend work → creates branch
           → Doc agent updates both PRs with generated docs
           → Human review gate (me) → merge → Doc agent finalizes changelog
```

Each agent writes structured logs to **PostgreSQL** (not vector DB—regular JSONB columns). I query this for debugging and billing transparency. When a client asks "how long did feature X take?", I can show: `Agent: 23 min, Human review: 12 min, Integration: 18 min`.

## Concrete Numbers From 8 Months of Production

| Metric | Before Agents | After Agents | Notes |
|--------|---------------|--------------|-------|
| Avg. component ticket | 3.2 hrs | 0.8 hrs | Includes review time |
| Backend CRUD ticket | 4.1 hrs | 0.75 hrs | Tests included |
| Documentation/PR | 45 min | 3 min | Auto-generated, human-approved |
| **My review time/PR** | — | **18 min** | This is my new bottleneck |
| Client-reported bugs | 2.3/month | 1.1/month | Agents don't forget edge cases in specs |

**Revenue impact:** I took on 3 additional retainer clients without hiring. My effective hourly rate went from $140 → $220 because the same calendar hours produce more billable deliverables.

## The Honest Limitation: Context Rot

Here's what nobody tells you: **agents accumulate stale context.**

Agent 1's pattern library gets outdated when the design system evolves. Agent 2's memory of "how we do auth" drifts when we rotate JWT secrets or add MFA. Agent 3 hallucinates breaking changes when a refactor touches 50 files but only 2 are semantic.

I spend ~3 hours/month **pruning memory**—deleting obsolete patterns, updating convention docs, rewriting few-shot examples. If I skip this for two months, quality drops noticeably. The agents start generating code that *looks* right but uses deprecated utilities or misses new security requirements.

This is the tax. It's not "set and forget." It's "set, monitor, prune, repeat."

## What I Wouldn't Delegate (Yet)

- **Architecture decisions**: Database schema design, service boundaries, tech stack choices
- **Client communication**: Scope negotiations, expectation setting, "this will take longer because..." conversations
- **Security-sensitive code**: Payment flows, auth logic, PII handling—I write and review these myself
- **Debugging production incidents**: Agents can't SSH into a container and `strace` a hanging process

## The Stack If You Want to Replicate This

| Layer | Tool | Cost |
|-------|------|------|
| Orchestration | LangGraph (self-hosted) | $0 |
| LLM | GPT-4o via API (batch pricing) | ~$180/mo |
| Hosting | Hetzner CX42 (8 vCPU, 16GB RAM) | $40/mo |
| Memory | PostgreSQL 16 + pgvector | Included in VPS |
| Observability | LangSmith (free tier) + custom dashboards | $0 |
| CI/CD | GitHub Actions | Included in plan |

Total: **~$220/month** for infrastructure that replaces ~$4,000/month of junior contractor time.

## One Practical Starting Point

Don't build three agents. Build **one** that solves your most repetitive, spec-driven task.

For me, it was "Figma → React component." I started with a 200-line Python script that called GPT-

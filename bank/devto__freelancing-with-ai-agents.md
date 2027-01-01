# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. Last year, I started delegating specific slices of my workflow to AI agents—not chat prompts, but persistent agents with memory, tool access, and defined responsibilities. They now handle roughly 40% of my billable hours. Here's the breakdown.

## What I Mean by "Agent"

Not a ChatGPT session. An agent is a configured system that:
- Maintains context across sessions (project specs, client preferences, codebase knowledge)
- Can execute tools: read/write files, run tests, hit APIs, query databases
- Follows a defined protocol for handoffs and escalation

I run mine locally with **LangGraph** + **Ollama** (Llama 3.1 70B) for privacy, plus a few cloud fallbacks for heavy lifting. Total monthly cost: ~$40 in API credits and electricity. Compare that to a junior subcontractor at $2,500/month.

## The Four Agents I Actually Use

### 1. Spec-to-Ticket Agent
**Input:** Raw client briefs, Loom transcripts, messy Notion pages  
**Output:** Structured Linear/GitHub issues with acceptance criteria, dependencies, and time estimates

```
Client sends: "We need a dashboard showing user retention by cohort"
Agent produces:
- Ticket: "Build retention cohort dashboard" (8 pts)
- Sub-tasks: DB migration, API endpoint, frontend components, tests
- Acceptance criteria: "Cohort size ≥ 100, date range picker, export CSV"
- Flags: "Needs design system approval for new chart components"
```

**My review time:** 3 minutes per brief. **Savings:** ~5 hours/week.

### 2. Code Review Agent
Runs on every PR. Checks:
- TypeScript strict mode compliance
- Test coverage delta (fails if < 80% on changed files)
- Bundle size impact (> 5KB triggers comment)
- Accessibility violations via axe-core
- Security: hardcoded secrets, SQL injection patterns

**False positive rate:** ~12%. I still read every PR, but I skip the mechanical checks. **Savings:** ~3 hours/week.

### 3. Documentation Agent
Watches my repo. When it detects:
- New public API endpoints → generates OpenAPI spec + Postman collection
- Schema changes → updates README examples
- Breaking changes → drafts migration guide

It commits to a `docs/auto` branch. I merge after a 30-second scan. **Savings:** ~2 hours/week.

### 4. Client Update Agent
Every Friday 4 PM, it:
1. Pulls closed tickets from Linear
2. Groups by client project
3. Writes a plain-English summary: "Shipped cohort dashboard. Known issue: export times out on >10k rows—fix queued for Monday."
4. Sends via my Gmail API (drafts only—I hit send)

Clients think I write these personally. I do read them. **Savings:** ~1.5 hours/week.

## The Setup That Took Me Three Weekends

**Weekend 1:** Local infrastructure. Ollama + LangGraph server + PostgreSQL for agent memory. Docker Compose file is 47 lines.

**Weekend 2:** Agent definitions. Each agent is a LangGraph state machine (~200 lines each). The spec-to-ticket agent took the longest—prompt engineering for "extract acceptance criteria from rambling Loom transcript" is iterative.

**Weekend 3:** Integration hooks. GitHub Actions for code review agent. Linear webhooks for spec-to-ticket. Cron job for client updates.

**Ongoing:** I spend ~30 minutes/week tuning prompts when agents drift.

## Concrete Numbers

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Billable hours/week | 32 | 32 (same) |
| Non-billable admin | 11 | 4.5 |
| Context-switching incidents | 8-10/day | 2-3/day |
| Time to first meaningful code on new project | 4 hours | 1.5 hours |
| Monthly tool cost | $0 | $40 |

I didn't reduce client hours. I reduced the *friction* between me and billable work.

## The Honest Trade-Off

**Agents make me worse at the first 10% of a new domain.**

When I start a project in an unfamiliar stack (say, Rust + Actix-web after years of Node), the spec-to-ticket agent produces plausible but subtly wrong tickets. The code review agent misses Rust-specific footguns. I catch these because I *review everything*, but I move slower initially than if I'd done the grunt work myself and built mental models.

The fix: I run new domains manually for the first 2-3 sprints, then hand off once patterns stabilize. This costs me ~20 hours per new stack. Worth it long-term, but it's real friction.

## What I Wouldn't Delegate

- Architecture decisions (database choice, service boundaries)
- Client relationship conversations
- Pricing/scope negotiations
- Debugging production incidents with unknown root cause
- Anything requiring "taste": API design, UX copy, component API ergonomics

Agents execute. I decide.

## If You Want to Try This

Start with **one** agent. The code review agent is lowest risk—it only comments, never merges. Point it at a side project first. Measure false positives. Tune until you trust it.

Then add the spec-to-ticket agent on a low-stakes client (or your own product work).

The documentation and client update agents are quality-of-life. Nice, not essential.

## The Stack Summary

- **Orchestration:** LangGraph (Python)
- **Local LLM:** Ollama + Llama 3.1 70B (4-bit quantized, 38GB VRAM on 2×3090)
- **Cloud fallback:** Anthropic Claude 3.5 Sonnet for complex reasoning
- **Memory:** PostgreSQL + pgvector for RAG over project history
- **Integrations:** Linear API, GitHub API, Gmail API, Notion API
- **Monitoring:** LangSmith (free tier) for tracing agent runs

Total hardware: $3,200 in used GPUs. Pays for itself in month two.

---

*I'm not selling a course or a SaaS. This is just what works for me. If you build something similar, I'd genuinely love to hear what you automate differently—reach me at [email] or [GitHub].*

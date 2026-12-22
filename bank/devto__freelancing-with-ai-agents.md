# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last month I billed 120 hours. About 48 of those hours never touched my keyboard.

I'm not talking about Grammarly or Copilot autocomplete. I mean actual agents—autonomous loops that take a brief, break it into tasks, execute them, and hand me something reviewable. The kind that can research a competitor's content strategy, draft three article outlines with SEO keywords mapped, and format the deliverable in Notion while I'm on a discovery call.

Here's the system that got me there, the tools that actually work, and the one trade-off I still haven't solved.

## The Architecture That Stuck

After six months of broken prototypes, three patterns survived contact with real client work:

**1. The Research Agent** — Gets a topic, crawls 20-30 sources, extracts claims with citations, outputs a structured brief. I use a custom LangGraph flow with Tavily for search, Firecrawl for full-page extraction, and a local Llama 3.1 70B for synthesis. Cost per brief: ~$0.40. Time saved: 2-3 hours.

**2. The Drafting Agent** — Takes the brief, my style guide (500-word markdown file with voice rules, forbidden phrases, formatting preferences), and produces a complete first draft. Same Llama 3.1 70B, different system prompt. Cost per 2,000-word article: ~$0.60. Time saved: 3-4 hours.

**3. The QA Agent** — Runs the draft through a checklist: fact-check against the research brief, verify all claims have citations, enforce style guide, check readability scores, flag hallucination patterns. Uses GPT-4o-mini for speed. Cost: ~$0.15. Time saved: 45 minutes.

Total agent cost per deliverable: ~$1.15. My rate makes that rounding error.

## The Tool Stack That Doesn't Require a DevOps Degree

I'm not running Kubernetes clusters. This runs on a $6/month Railway instance and a local Mac Studio.

| Layer | Tool | Why It Stayed |
|-------|------|---------------|
| Orchestration | LangGraph | Stateful, debuggable, handles loops without losing context |
| Search | Tavily API | Built for agents, returns structured results, cheap at scale |
| Extraction | Firecrawl | Handles JS-heavy sites, markdown output, self-hosted option |
| Local LLM | Ollama + Llama 3.1 70B | Zero marginal cost, data stays local, fast enough |
| Cloud LLM | OpenRouter (GPT-4o-mini, Claude 3.5 Sonnet) | Fallback for reasoning-heavy steps, pay-per-use |
| Vector DB | Qdrant (local) | Stores research chunks for reuse across projects |
| UI | Custom Streamlit dashboard | One screen: paste brief → watch logs → download deliverable |

The entire stack is ~300 lines of Python. No LangChain, no CrewAI, no AutoGen. Those frameworks add abstraction layers that make debugging feel like archaeology. LangGraph gives me the graph structure I need without hiding the execution.

## A Real Workflow: Technical Blog Post for a SaaS Client

**Input:** "Write a 2,500-word post on 'database connection pooling in Kubernetes' for mid-level backend engineers. Target keyword: 'kubernetes connection pooling'. Include code examples. Match our blog voice."

**Step 1 — Research Agent (3 minutes, $0.40)**
- Queries: "kubernetes connection pooling best practices", "pgbouncer kubernetes sidecar pattern", "connection pool sizing formula", "common pitfalls"
- Crawls 24 sources: Kubernetes docs, CloudNativePG operator docs, PgBouncer wiki, 3 engineering blogs, 2 incident postmortems
- Outputs: `research_brief.md` with 47 cited claims, 12 code snippets, keyword map

**Step 2 — Drafting Agent (5 minutes, $0.60)**
- Reads research brief + style guide
- Produces: `draft_v1.md` — 2,600 words, H2/H3 structure matching keyword map, 8 code blocks, 14 internal link placeholders

**Step 3 — QA Agent (45 seconds, $0.15)**
- Flags: 2 claims without citations, 1 code example uses deprecated API, readability score 14.2 (target: 12-13)
- Outputs: `qa_report.json` + annotated draft

**Step 4 — My Review (25 minutes)**
- Fix flagged items
- Swap 2 generic examples for client-specific ones from their repo
- Adjust tone in 3 sections where the agent defaulted to "textbook voice"
- Final polish

**Total elapsed:** ~35 minutes of my time. **Billable value:** 4 hours.

## The Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg hours per 2,500-word technical post | 4.5 | 1.2 |
| Research time per project | 2-3 hrs | 15 min |
| First-draft time | 2.5-3 hrs | 5 min |
| Revision cycles per client | 2.3 | 1.1 |
| Monthly billable capacity | ~100 hrs | ~160 hrs |
| Effective hourly rate | $150 | $240 |

The revision cycle drop is the hidden lever. Clients get cleaner first drafts because the QA agent catches the boring errors I used to miss at 11 PM.

## The Limitation I Haven't Cracked

**Context continuity across projects.**

Each agent run is stateless. The research agent doesn't remember that Client A prefers "PostgreSQL" over "Postgres" or that Client B's CTO hates the phrase "best practice." The drafting agent doesn't know that last month's Kubernetes post for Client C used a specific diagram style they want replicated.

I've tried:
- Stuffing context into system prompts (token bloat, diminishing returns)
- Vector DB lookups of past deliverables (retrieval noise, stale preferences)
- A "style memory" JSON that agents read (maintenance burden, I forget to update it)

The honest answer: I still spend 15-20 minutes per project manually briefing the agents on client-specific quirks. That's the tax. It's worth paying, but it's not zero.

## What I'd Tell My Past Self

1. **

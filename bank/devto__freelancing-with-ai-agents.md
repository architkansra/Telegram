# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last month I billed 120 hours. Roughly 48 of those hours never touched my keyboard.

I'm not talking about ChatGPT prompts or GitHub Copilot suggestions. I mean actual agents—autonomous loops that plan, execute, and iterate on defined tasks while I'm asleep or in a client meeting.

Here's the system I built, what it actually handles, and where it still falls short.

## The Stack That Actually Works

**Primary orchestration:** LangGraph (not LangChain—the graph-based state machine approach handles branching logic without the spaghetti code)

**LLM providers:** Claude 3.5 Sonnet for planning and code generation, GPT-4o for structured extraction and classification tasks. I route by capability, not loyalty.

**Tooling layer:** Custom Python wrappers around the usual suspects—GitHub API, Linear, Notion, Stripe, Slack. Each tool has a strict schema and retry logic with exponential backoff.

**Observability:** LangSmith for tracing, but I export critical runs to a local SQLite database for my own audit trail. Cloud observability is nice; local queries are faster when a client asks "why did the agent do X?"

## Three Agents That Earn Their Keep

### 1. The Proposal Drafter

**Trigger:** New lead in Notion with status "Qualified"

**Flow:**
1. Pulls lead context: company size, tech stack, stated problem, budget signals
2. Queries my past proposals (vector store of 200+ proposals, tagged by industry, tech, outcome)
3. Generates three variants: conservative, standard, aggressive scope
4. Scores each against my win-rate heuristics (industry match × budget clarity × timeline realism)
5. Presents top variant in Notion with tracked changes highlighting assumptions

**My edit time:** 12 minutes average. Down from 90 minutes.

**Hard constraint:** Never sends without my explicit approval. The agent creates; I commit.

### 2. The Spec-to-Task Decomposer

**Trigger:** Signed SOW moved to "Active" in Linear

**Flow:**
1. Ingests the full SOW, acceptance criteria, and any client-provided docs
2. Builds a dependency graph of deliverables
3. Generates Linear issues with: title, description, acceptance criteria, story points, suggested assignee (me or subcontractor), and blocked-by links
4. Flags ambiguities—missing API specs, undefined edge cases, vague "fast" or "scalable" requirements
5. Posts summary to the project Slack channel with a "Review & Approve" button

**Accuracy:** ~85% of generated tasks survive my review unchanged. The 15% are usually integration details the SOW glossed over.

**Time saved:** 3-4 hours per project kickoff.

### 3. The Invoice & Follow-Up Agent

**Trigger:** Calendar date (1st and 15th) OR project milestone marked "Delivered" in Linear

**Flow:**
1. Cross-references completed milestones against payment schedule in Notion
2. Generates invoice PDF via Stripe API with line items mapped to SOW sections
3. Sends via email with client-specific payment terms (Net 15, Net 30, etc.)
4. Schedules escalation: polite nudge at Day 7, firmer at Day 14, "pause work" notice at Day 21
5. Logs everything in Notion with payment status sync

**Collection rate:** 94% within terms. The 6% are almost always enterprise procurement delays, not client resistance.

## The Workflow That Connects Them

```
Lead → Proposal Agent → Signed SOW → Decomposer → Linear Project
                                                        ↓
                            Invoice Agent ← Milestone Done ← Execution (me)
```

Each agent writes structured JSON to a shared "context bus" (a Postgres table with JSONB columns). This means:
- Agents can be swapped independently
- I can replay any agent run with modified parameters
- Debugging is `SELECT * FROM agent_runs WHERE run_id = '...'`

## Where It Breaks (The Honest Part)

**Context rot.** Agents work on the information they're given. When a client Slacks me "actually, can we also add dark mode?" and I forget to update the Linear issue, the decomposer agent doesn't know. The invoice agent bills for the original scope. The proposal agent's win-rate model learns from stale data.

I've tried auto-ingesting Slack/email. The noise-to-signal ratio destroys more than it creates. My current fix: a daily 10-minute "context sync" where I manually update the source of truth. It's not automated. It works.

**Hallucinated dependencies.** The decomposer occasionally invents blocking relationships that don't exist—usually when the SOW uses vague language like "integrate with existing auth." I catch these in review, but they slip through ~8% of the time.

**Client-facing risk.** I never let agents communicate directly with clients. The proposal draft goes to me. The invoice goes to me first. The task list goes to me. One misworded automated email to a VP of Engineering costs more than a year of agent savings.

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Proposal turnaround | 2-3 days | 4 hours |
| Kickoff-to-first-task | 4 hours | 45 minutes |
| Invoice generation | 30 min | 3 min |
| Overdue invoices (>30 days) | 18% | 6% |
| My weekly admin hours | 12 | 5 |

**Revenue impact:** Not directly measurable. But I've taken on 3 additional retainer clients in the same working hours because the administrative ceiling lifted.

## What I'd Tell My Past Self

Start with one agent. The invoice agent. It's the lowest risk, highest immediate ROI, and teaches you the orchestration patterns without touching client-facing deliverables.

Don't build a framework. Build one agent, hardcode its tools, make it work. Extract patterns *after* the third agent.

Pay for the good LLM. The difference between Sonnet and Haiku on complex decomposition is the difference between "review and approve" and "rewrite from scratch."

And keep the daily context sync. No agent fixes human forgetfulness.

# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Six months ago I was turning down work. Not because I didn't want the money — because I physically couldn't deliver it on time. Three retainer clients, two one-off projects, and a backlog of proposals meant 60-hour weeks and weekends lost to context switching.

Then I built a system of AI agents that now handles roughly 40% of my billable hours. Not "AI-assisted." Actual agents that execute multi-step workflows while I focus on the parts clients actually pay premium rates for.

Here's the architecture, the tools, and the honest trade-offs.

---

## The Agent Stack I Actually Run

**Primary orchestration:** n8n (self-hosted on a $12/month Hetzner VPS)  
**LLM routing:** OpenRouter with fallback chains — Claude 3.5 Sonnet for reasoning, GPT-4o for structured output, Llama 3.1 70B for high-volume/low-stakes tasks  
**Vector storage:** Qdrant for project context, client preferences, and reusable assets  
**Execution environment:** Python scripts in Docker containers for anything requiring file I/O, API calls, or data transformation  
**Monitoring:** Langfuse for tracing, cost tracking, and debugging failed runs

Total infrastructure cost: ~$47/month including API calls at current volume.

---

## Agent 1: Proposal Drafting (Saves 3-4 hours/week)

**Trigger:** New lead email → webhook → n8n workflow

**Workflow:**
1. Extract client name, project scope, budget signals, and tech stack from email thread
2. Query Qdrant for 3-5 most similar past proposals (tagged by industry, tech stack, project size)
3. Pull client's website, LinkedIn, and any public repo data via Firecrawl
4. Generate tailored proposal using a structured prompt that enforces: problem statement, approach, timeline with buffers, pricing tiers, and specific risks
5. Output to Google Doc with merge tags for my review

**Numbers:** 12 minutes from lead email to review-ready draft. I spend ~8 minutes editing. Previously: 90-120 minutes per proposal.

**Limitation:** The agent hallucinates technical details ~15% of the time when the client's stack is niche. I catch these in review, but it means I can't fully automate the send step.

---

## Agent 2: Code Review Prep (Saves 5-6 hours/week)

**Trigger:** GitHub PR opened → webhook → n8n workflow

**Workflow:**
1. Fetch diff, linked issue, and relevant repo context (architecture docs, coding standards, recent similar PRs)
2. Run static analysis via custom rules (TypeScript strictness, React patterns, security linting)
3. Generate structured review: critical issues, suggestions, nitpicks, and "approve with comments" summary
4. Post as draft PR review; ping me on Slack with one-click "publish" or "regenerate" buttons

**Numbers:** 45 seconds per PR. I review the agent's output in 2-3 minutes vs 15-20 minutes manual. Catches ~80% of the issues I'd flag myself.

**Trade-off:** False positives on architectural decisions. The agent flags "prefer composition over inheritance" on a legitimate strategy pattern. I've tuned the prompt three times — still happens ~10% of reviews.

---

## Agent 3: Status Reports & Client Comms (Saves 2-3 hours/week)

**Trigger:** Weekly cron (Mondays 9 AM) + ad-hoc via Slack slash command

**Workflow:**
1. Pull GitHub activity, Jira/Linear tickets, time entries (Toggl), and calendar events for each active client
2. Cross-reference with project goals and blockers from previous reports
3. Generate: executive summary, progress vs. plan, risks, decisions needed, next week's focus
4. Format per client preference (Notion page, email, Slack message, PDF)
5. Queue for my 5-minute review before send

**Numbers:** 3 minutes per client report. Previously 20-30 minutes each.

**Honest limitation:** The agent can't detect "vibe" risks — client frustration in Slack, scope creep in casual conversation, stakeholder politics. I still need 1:1 calls for that.

---

## Agent 4: Asset Generation & Repurposing (Saves 4-5 hours/week)

**Trigger:** Completed deliverable → manual tag "repurpose" in Linear

**Workflow:**
1. Ingest deliverable (code, design, document, architecture diagram)
2. Generate: README, API docs, onboarding guide, test plan, migration checklist, blog post draft, tweet thread, LinkedIn post
3. Each asset type has its own prompt template with client-specific voice examples
4. Output to shared Notion database with status tags

**Numbers:** 90 seconds for full asset suite. I publish ~60% after light editing.

**Trade-off:** Generic feel on thought-leadership content. The blog posts read "competent but not distinctive." I rewrite the intro and conclusion myself — the middle sections are fine.

---

## The Orchestration Layer: How They Talk to Each Other

Agents share context through Qdrant collections:
- `client_context` — preferences, communication style, key contacts, tech stack, budget cycles
- `project_memory` — decisions, blockers, tribal knowledge, "why we did it this way"
- `reusable_assets` — code snippets, diagrams, templates, approved copy

When Agent 1 drafts a proposal, it writes the client profile to `client_context`. Agent 3 reads it for tone. Agent 4 uses it for voice consistency.

This is the difference between "using AI tools" and "running agents." Tools are stateless. Agents accumulate institutional memory.

---

## What I Still Do Myself (And Why)

| Task | Why Not Automated |
|------|-------------------|
| Architecture decisions | Requires business context the agent doesn't have |
| Pricing strategy | Too much nuance: relationship value, opportunity cost, market signals |
| Difficult conversations | Scope creep pushback, timeline slips, quality issues |
| Hiring/subcontracting | Trust assessment, cultural fit, portfolio evaluation |
| New tech evaluation | Hands-on prototyping beats research synthesis |

The pattern: high judgment, high trust, high ambiguity → me. Repeatable, structured, context-rich → agents.

---

## Cost Breakdown (Monthly, at ~150 Agent Runs)

| Component | Cost |
|-----------|------|
| Hetzner VPS (n8n + Qdrant + Langfuse) | $12 |
| OpenRouter API (mixed models) | $28 |
| Firecrawl API | $7 |
|

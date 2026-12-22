# Freelancing with AI agents

# How I Built a Freelance Income Floor Using AI Agents (And Where It Still Fails Me)

I used to spend 40% of my billable hours on work clients never see: proposal writing, scope clarification emails, status updates, invoice chasing, context switching between three different Slack workspaces. The actual coding? Maybe 60% on a good week.

Six months ago I started delegating the invisible work to a small fleet of specialized agents. My billable percentage climbed to 82%. My rate didn't change. My hours didn't increase. I just stopped doing the work that doesn't compound.

Here's the system, the tools, the numbers, and the one thing that still burns me.

---

## The Agent Roster

I run five agents. Each has a single job, a dedicated context window, and a clear handoff protocol. I built them in **LangGraph** because I needed stateful, multi-step workflows with human-in-the-loop checkpoints—not chatbot wrappers.

| Agent | Trigger | Output | Human Gate |
|-------|---------|--------|------------|
| **Proposal Drafter** | New lead in Notion | 80% complete proposal in Google Docs | I rewrite the "approach" section |
| **Scope Clarifier** | Client replies "sounds good" | Structured questions + assumptions doc | I approve before sending |
| **Status Synthesizer** | Daily at 5pm | One-paragraph update per active project | I hit send |
| **Invoice Chaser** | Net-15 overdue | Escalating reminder sequence | I approve first escalation |
| **Context Packager** | New task assigned | README + file tree + test commands for the repo | I verify once per project |

Each agent lives in its own **LangGraph Studio** project. I version-control the graphs in a private repo. When something breaks, I `git bisect` the graph definition, not the prompt.

---

## The Proposal Agent: From 90 Minutes to 12

Before: I'd open the RFP, copy-paste into a template, hunt for relevant case studies, write a custom approach section, calculate hours, format the table, proofread. Ninety minutes minimum.

Now: The lead hits Notion. A webhook fires. The agent:
1. Pulls the RFP text + client domain research (via **Firecrawl** scrape of their site)
2. Queries my **Notion case study database** for 3 relevant projects (tagged by tech stack, industry, project size)
3. Drafts the proposal in a **Google Doc template** using the **Google Docs API** (not copy-paste—structured writes to named ranges)
4. Calculates hours using my **historical velocity spreadsheet** (last 20 projects, median hours per feature type)
5. Leaves the "Technical Approach" section as `[[HUMAN: APPROACH]]` placeholder

I open the doc, spend 8 minutes writing the approach, 4 minutes reviewing numbers. Done.

**Time saved per proposal: 78 minutes.**
**Proposals sent per month: 12–15.**
**Hours reclaimed: ~19.**

The agent gets the tone right because I fed it 47 of my actual sent proposals as few-shot examples in the system prompt. Not "professional and concise"—my actual voice.

---

## The Scope Clarifier: Preventing the $3K Misunderstand

Two years ago I lost $3,200 on a fixed-bid project because the client assumed "admin dashboard" included user impersonation, audit logs, and role-based permissions. I assumed CRUD + charts. We discovered this in week 3.

The Scope Clarifier runs when a client signals readiness. It:
1. Reads the signed proposal + all email/Slack context (via **Gmail API** + **Slack SDK**)
2. Generates 12–15 specific questions grouped by: **Data**, **Auth**, **Integrations**, **Edge Cases**, **Non-Functional**
3. Outputs an **Assumptions Document** in Notion with every implicit decision made explicit
4. Sends me a Slack DM with the top 3 highest-risk assumptions

I review, add 2–3 questions from experience, approve. The agent sends it to the client via Gmail API.

**Misunderstanding disputes since deploying: 0.**
**Time per project: 22 minutes (me) + 3 minutes (agent).**

---

## The Status Synthesizer: The Only Thing My Clients Read

I used to write three different status formats: one for the non-technical PM, one for the technical lead, one for the weekly all-hands. Now one agent runs daily at 5pm via **GitHub Actions**:

1. Fetches my **Linear** commits, PRs, and comments per project (last 24h)
2. Pulls **GitHub** check runs, deployment status
3. Reads my **Obsidian daily note** (where I dump 3 bullets: shipped, blocked, decided)
4. Generates three variants from one synthesis:
   - **Client-facing**: 3 sentences, business outcomes, zero jargon
   - **Technical lead**: Files changed, tests added, perf notes
   - **Internal log**: Raw bullets + links for my Friday review

I get one Slack message with all three. I edit the client version if needed (rarely). Hit "Approve" in Slack → agent posts to the right channels via **Slack Bolt**.

**Time per day: 4 minutes.**
**Client satisfaction scores (quarterly survey): 4.8/5 on communication.**

---

## The Invoice Chaser: Polite but Relentless

I hate chasing money. The agent doesn't.

**Net-15:** Friendly reminder, "Just confirming receipt."
**Net-30:** "Checking in—let me know if you need a revised invoice."
**Net-45:** "Per our agreement, late fees apply after 45 days. Here's the updated total."
**Net-60:** "Escalating to [contact name]. Pausing work until resolved."

Each escalation requires my approval via a Slack button. I've approved the Net-45 message twice in 18 months. The Net-15 reminder alone cut my average collection from 38 days to 22.

**Revenue collected faster per year: ~$18K in improved cash flow.**
**Mental energy spent on invoices: near zero.**

---

## The Context Packager

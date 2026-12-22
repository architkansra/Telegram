# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Six months ago I was turning down work. Not because I didn't want it — because I physically couldn't deliver it on time. Three retainer clients, two one-off projects, and a backlog of proposals meant 60-hour weeks and weekend "catch-up" sessions that never actually caught me up.

Then I built an agent system that handles the parts of freelancing that don't require my judgment. Not "AI assistance." Agents. There's a difference.

## The Setup That Actually Works

I run three agents through a local n8n instance on a $6/month VPS. Each agent has a single, narrowly defined job:

**Agent 1 — Proposal Drafting**  
Input: Client brief + my portfolio CSV + rate card. Output: A complete proposal in my voice, with specific deliverables, timeline, and pricing. I review and send. Time saved per proposal: 45 minutes → 8 minutes.

**Agent 2 — Project Onboarding**  
Trigger: Signed contract in HelloSign. Actions: Creates Notion project workspace, populates task database from template, sends client welcome email with calendar link for kickoff, creates Slack channel, invoices 50% deposit via Stripe. Zero manual steps.

**Agent 3 — Status Reporting**  
Runs every Friday 4 PM. Pulls: GitHub commits, Notion task completion, time entries from Toggl, calendar meetings. Generates a one-page client update in my writing style. I add two sentences of context and hit send. Time: 3 minutes vs. 30 minutes.

The stack: n8n (orchestration), GPT-4o-mini (drafting), local Llama 3.1 70B via Ollama (sensitive data), Notion API, GitHub API, Stripe API, Toggl API. Total monthly cost: $47 including the VPS.

## What I Learned the Hard Way

**Agents need guardrails, not prompts.**  
My first proposal agent hallucinated a "dedicated Slack channel" deliverable I never offer. Fixed by giving it a JSON schema of allowed deliverables and a "refuse if not in schema" rule. Now it fails loudly instead of hallucinating quietly.

**Context windows are not memory.**  
The onboarding agent forgot a client's timezone preference between contract signing and kickoff scheduling. Solution: A persistent SQLite database keyed by client email. Every agent reads/writes to it. Now the proposal agent knows the client's budget range before I even open the brief.

**Human review points are non-negotiable.**  
I tried auto-sending status reports. One Friday the agent pulled a reverted commit as "completed work." Client replied confused. Now every agent output lands in a Notion "Review" database. I approve with a checkbox. Adds 2 minutes. Prevents embarrassment.

## The Numbers After Three Months

| Metric | Before | After |
|--------|--------|-------|
| Proposals sent/month | 4 | 11 |
| Billable hours/week | 22 | 31 |
| Admin hours/week | 18 | 6 |
| Weekend work | Every week | 2×/month |
| Monthly revenue | $8,400 | $12,600 |

The revenue jump isn't magic. I simply have capacity for more billable work because the administrative drag dropped from 45% of my week to 16%.

## The Trade-off Nobody Mentions

**You become a systems maintainer.**  
When the Notion API changes pagination (happened twice), my onboarding agent breaks. When GPT-4o-mini gets a personality shift, proposals sound "corporate." I spend 3-4 hours/month debugging agent failures. That's 3-4 hours I'm not billing.

If you hate reading API changelogs or debugging JSON parsing errors, this approach will frustrate you more than the admin work it replaces.

## What's Next for Me

I'm building a fourth agent: **scope creep detection**. It compares current task list against original proposal deliverables, flags additions, and drafts a change order. Early testing catches 80% of scope expansions before they become unpaid work.

But I'm not automating client calls. Not code reviews. Not architecture decisions. The agents handle the *plumbing*. I keep the *craft*.

---

**Want the n8n workflows?** I've exported sanitized versions (API keys removed, client data stripped) to [this GitHub repo](https://github.com/yourhandle/freelance-agents). README includes setup instructions for the VPS, Ollama, and each integration. PRs welcome if you improve the guardrails.

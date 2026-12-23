# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 40% of My Freelance Work

I used to spend Tuesday mornings reformatting client briefs into project plans. Three hours, every week, turning messy notes into structured tasks with dependencies and timelines. Now an agent does it in four minutes while I drink coffee.

Here's the setup that actually works for me.

## The Stack

**Primary agent:** Claude with a custom system prompt I've refined over six months. **Orchestration:** Zapier for triggering, Notion for context storage, Linear for task output. **Cost:** About $40/month in API calls, saves me roughly 12 hours weekly.

The prompt lives in a Notion page so I can version it. Current iteration is v7.2. Each version solves a specific failure mode from the previous one.

## What I Actually Delegate

**Brief-to-spec conversion.** Clients send voice notes, Slack threads, half-formed emails. The agent extracts: project scope, success criteria, technical constraints, timeline, budget guardrails. Outputs a Linear project with epics, issues, and dependencies. I review in 10 minutes instead of writing for three hours.

**Recurring status reports.** Every Friday, the agent pulls Linear activity, GitHub commits, and Notion updates. Generates a client-facing summary: what shipped, what's blocked, what needs decisions. I add two sentences of context and send. Used to take 45 minutes. Now takes three.

**Invoice drafting.** The agent reads my time-tracking exports, matches entries to client projects, applies the right rates, formats to each client's preferred template. I verify totals and send. Eliminates the Sunday night invoice panic.

**Proposal scaffolding.** New inquiry comes in. Agent pulls the client's industry, company size, tech stack from public sources. Drafts a proposal structure with relevant case studies, suggested approach, timeline options, pricing tiers. I customize the strategy section and pricing. Cuts proposal time from four hours to 90 minutes.

## The Prompt Pattern That Works

```
You are a senior project manager at a boutique dev shop.
Context: [Notion page with client details, rates, templates]
Task: [specific deliverable]
Constraints: [format, tone, required sections]
Output: [Linear-ready JSON / Markdown / HTML]
Failure mode: If uncertain, flag for human review rather than guess.
```

The "flag for review" instruction is the single most important line. Without it, the agent hallucinates dependencies or invents budget numbers. With it, I get a clean draft plus a "needs clarification" list.

## Where It Falls Apart

**Context drift.** After three or four handoffs between agents (brief → spec → tasks → status), the original client nuance degrades. A joke about "make it pop" becomes a literal UI requirement. I catch this in review, but it means I can't fully step away.

**New client onboarding.** First project with a new client always needs heavy human involvement. The agent doesn't know their communication style, their stakeholders, their unwritten rules. I spend the first two weeks manually managing, then feed those patterns back into the system.

**Scope creep detection.** The agent flags explicit scope changes. It misses implicit ones—client casually mentioning "while you're in there" during a Loom call. That's still on me.

## The Numbers

| Task | Before | After | Review Time |
|------|--------|-------|-------------|
| Brief → spec | 3 hrs | 4 min | 10 min |
| Weekly status | 45 min | 3 min | 2 min |
| Invoice draft | 60 min | 2 min | 5 min |
| Proposal scaffold | 4 hrs | 90 min | 30 min |

Net weekly savings: ~11.5 hours. That's not "10x productivity." It's reclaiming the administrative tax so I can bill for strategy and code instead.

## What I'd Tell My Past Self

Start with one workflow. Not "AI agents" plural. One specific handoff that hurts. For me it was brief-to-spec. I built that prompt over three weekends, tested on five past projects, measured the delta. Only then did I add the second workflow.

Don't try to build a general-purpose assistant. Build a specialist that does one annoying thing perfectly. Then clone the pattern.

The system prompt is now the most valuable IP in my business. I back it up weekly. If Notion disappears tomorrow, I lose my project history—but I keep the brain.

# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work

The pitch for AI agents usually sounds like magic: "Automate your entire business!" The reality is messier and more useful. I've spent the last two years building a small fleet of agents that handle the repetitive parts of my consulting practice—proposal drafting, code review summaries, invoice follow-ups, and client status reports. They don't replace my expertise. They just stop me from doing $50/hour work at $500/hour rates.

## What an Agent Actually Is in My Setup

An agent, for me, is a prompt chain with memory and tool access. Not a chatbot. Not a workflow automation. The distinction matters because it determines where the failure points live.

My proposal agent: I feed it a client brief, my rate card, and three past proposals that won similar work. It drafts a response, flags assumptions I should verify, and outputs a Google Doc I can edit in five minutes instead of writing from scratch in forty.

My code review agent: It pulls the PR diff, runs it against our team style guide (stored as a markdown file in the repo), checks for the specific anti-patterns we've caught in postmortems, and posts a summary to Slack with line references. I still read the code. I just don't write the "nit: trailing whitespace" comments anymore.

My invoice agent: It watches my Harvest timer, matches entries to the client's PO number format, generates the PDF, emails it, and creates a follow-up task in Todoist for day 30 if unpaid. I approve the draft. That's it.

## The Stack That Actually Works

I've tried LangChain, AutoGPT, BabyAGI, and half a dozen "agent frameworks." They add abstraction layers that make debugging harder. My production agents run on:

**Core:** Python scripts triggered by cron or webhook. No framework. Just `requests`, `openai`, and the relevant SDKs (GitHub, Slack, Gmail, Harvest, Todoist).

**Memory:** A SQLite database per agent. One table for conversation history, one for learned preferences (client hates the word "synergy," prefers "alignment"), one for few-shot examples that worked well. Total size: ~40MB across all agents.

**Prompt versioning:** Each agent's system prompt lives in a text file in git. When I tweak the proposal agent's tone, I commit. When it regresses, I revert. This saved me three times last quarter.

**Evaluation:** I keep a `eval_set.jsonl` for each agent—20 representative inputs with my ideal outputs. After any prompt change, I run the batch and diff. If quality drops, I don't ship. This catches the "it seemed better in testing" problem.

**Cost tracking:** Every agent logs token usage to a Google Sheet. The proposal agent averages $0.12 per draft. The code review agent runs about $0.08 per PR. Monthly total across six agents: $34-52. Cheaper than a virtual assistant, available 2am on Sunday.

## The Workflow That Keeps Me Honest

Every agent follows the same loop:

1. **Trigger** (webhook, cron, manual CLI command)
2. **Gather context** (API calls, DB reads, file reads)
3. **Draft** (LLM call with system prompt + few-shot examples + context)
4. **Validate** (deterministic checks: required fields present, no hallucinated PO numbers, word count in range)
5. **Present for approval** (Slack message with "Approve / Edit / Reject" buttons, or Google Doc comment, or email draft)
6. **Execute on approval** (send email, create PR comment, generate invoice)
7. **Log** (input, output, approval decision, tokens, latency)

Step 4 is where most "autonomous agent" demos fail. They skip validation. They skip approval. They assume the LLM output is safe. Mine isn't. The proposal agent once invented a deliverable I don't offer. The validation step caught it because "workshop" wasn't in my service catalog JSON. The invoice agent once used last year's PO format for a returning client. Validation caught the regex mismatch.

## Concrete Time Savings

Tracked over six months:

| Task | Before | After | Net Weekly Savings |
|------|--------|-------|-------------------|
| Proposal drafting (2-3/week) | 45 min each | 8 min review + edit | ~1.5 hrs |
| Code review summaries (15-20/week) | 12 min each | 2 min scan + approve | ~3 hrs |
| Invoice generation & follow-up | 20 min each | 3 min approve | ~1 hr |
| Client status reports (weekly) | 30 min | 5 min review | ~20 min |
| **Total** | | | **~5.8 hrs/week** |

At my billable rate, that's roughly $2,900/week in reclaimed capacity. The agents cost $120/month in API calls. The ROI is obvious.

But the real value isn't the hours. It's the cognitive load. I don't context-switch into "admin mode" anymore. I stay in "expert mode" longer. That compounds.

## The Limitation No One Talks About

Agents calcify.

My proposal agent learned my 2023 voice. Six months later, my positioning shifted—more strategy, less implementation. The agent kept drafting "I'll build your dashboard" proposals when I now sell "I'll help you decide if you need a dashboard." The few-shot examples were stale. The service catalog was outdated. The validation rules still passed because the structure was fine. The *substance* was wrong.

I didn't notice for three weeks. Three proposals went out with the old framing. One client asked, "Wait, I thought you did strategy now?" That was a $15k conversation I almost lost.

The fix: a monthly "agent audit" on my calendar. One hour. I read the last 10 outputs from each agent. I update the few-shot examples. I refresh the service catalog. I tweak the system prompt. If I skip this, the agents drift. They don't break loudly. They just slowly become a slightly worse version of me from six months ago.

This is the trade-off: **agents require maintenance discipline that feels optional until it isn't.** The time you save on execution gets reallocated to curation. Net positive, but not zero-maintenance.

## Starting Small: Your First Agent This Weekend

Don't build a fleet. Build one thing that annoys you weekly.

**Pick a task that meets all four criteria:**
1. Recurring (weekly or more)
2. Structured output (email, doc, comment, JSON)
3. Clear quality bar (you know exactly what "good" looks like)
4.

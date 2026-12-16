# Freelancing with AI agents

# How I Use AI Agents to Handle the Boring 60% of Freelance Work

The pitch for AI agents usually sounds like magic: "Automate your entire business!" The reality after six months of building and deploying them for my own freelance practice: they handle about 60% of the work reliably, 30% with supervision, and 10% not at all. Here's what that actually looks like.

## The Stack I Actually Use

**Core orchestration:** n8n self-hosted on a $6/month Hetzner VPS. I tried Zapier and Make first—n8n's ability to run custom Python/Node between nodes and keep data on my own infrastructure won out.

**LLM routing:** OpenRouter with a fallback chain: Claude 3.5 Sonnet → GPT-4o → local Llama 3.1 70B via Ollama for the non-sensitive stuff. Cost averages $18-22/month for my volume.

**Vector storage:** Qdrant on the same VPS. Holds client context, past deliverables, style guides—about 2,000 chunks total.

**Monitoring:** Langfuse for tracing, Uptime Kuma for n8n health. I get a Telegram alert if any workflow fails twice in an hour.

## Agent 1: Proposal Drafting (Saves ~3 hours/week)

**Trigger:** New email in "leads" Gmail label → webhook → n8n workflow.

**Process:**
1. Extracts client name, project scope, budget signals from email thread
2. Queries Qdrant for 3-5 most relevant past proposals + deliverables
3. Builds context pack: client industry, tech stack mentioned, my relevant case studies
4. Sonnet drafts proposal using my template (executive summary → approach → timeline → pricing → next steps)
5. Outputs to Google Doc in "drafts" folder, tags me in Asana

**Where it fails:** Complex multi-phase engagements where pricing depends on discovery. I still write those from scratch. Also misses nuance like "client mentioned they got burned by last freelancer"—I add the trust-building language manually.

**Numbers:** 12 proposals/month average. Agent produces usable first draft in ~90 seconds. I spend 15-20 minutes editing vs 2-3 hours writing from blank page.

## Agent 2: Scope Change Detection (Prevents ~$2-4k/month in scope creep)

**Trigger:** Any reply on active project threads in Gmail/Slack.

**Process:**
1. Classifies message: "new request," "clarification," "approval," "other"
2. For "new request": compares against signed SOW in Notion
3. If net-new work detected → drafts change order with estimated hours, sends to me for review
4. Auto-logs in Harvest project notes

**The prompt that matters:** "Only flag requests that would take >30 minutes and aren't explicitly covered in Section 3 of the SOW. Ignore questions, clarifications, and 'while you're at it' comments under 15 minutes."

**False positive rate:** ~15%. Mostly catches "quick question" that turns into a two-hour refactor. I'd rather review 2-3 false flags/week than miss one.

## Agent 3: Status Report Generation (Eliminates Friday afternoon dread)

**Trigger:** Cron every Friday 4 PM.

**Process:**
1. Pulls Harvest time entries for week, groups by project/task
2. Queries Linear for tickets moved to Done/In Review
3. Checks GitHub for merged PRs linked to project boards
4. Sonnet synthesizes: "What shipped, what's blocked, what's next week, risks"
5. Outputs to client-specific Notion page, emails stakeholder summary

**Customization per client:** Enterprise clients get formal "RAG status + risks + decisions needed." Startup founders get three bullets and a "blockers" line. Template selection happens via client config in Notion database.

**Time saved:** 45 minutes → 3 minutes review. Quality is consistent—no more "I'll send it Monday" turning into Wednesday.

## Agent 4: Invoice & Payment Follow-up (Collects ~$8k/year I'd otherwise forget)

**Trigger:** Invoice due date - 3 days, due date, due date + 7, +14, +30.

**Process:**
1. Checks Stripe/QuickBooks for unpaid invoices
2. Drafts escalation-appropriate email (friendly reminder → firm → "per our agreement, work pauses")
3. Sends from my Gmail via n8n Gmail node (looks like me, sent from my account)
4. Logs communication in Notion client record

**The guardrail:** Never sends without my approval on +14 and +30 day escalations. n8n pauses workflow, sends me Telegram with draft, I reply "send" or edit.

**Result:** Average payment cycle dropped from 38 days to 22. Two clients who consistently paid at 60+ days now pay at 30.

## The 10% That Still Requires Me

- **Architecture decisions** with trade-offs clients need to understand
- **Difficult conversations**: firing a vendor, pushing back on unrealistic deadlines, renegotiating rates
- **Code review** on security-sensitive paths (auth, payments, PII handling)
- **Client onboarding calls**: the relationship-building that makes the other 90% possible

## One Honest Trade-off

Building and maintaining this system took ~40 hours upfront and ~2 hours/month maintenance. At my bill rate, that's $8-10k invested. It paid for itself in month three, but **if you're billing under $100/hour or have <5 concurrent clients, the ROI math doesn't work**. Hire a VA for $1,500/month instead.

## What I'd Build Next

A "pre-mortem agent" that ingests project kickoff notes and flags: "Last three projects with this tech stack + timeline had 40% scope increase by week 4." Pattern matching on my own history, not generic advice.

---

**If you want the n8n workflows:** I exported sanitized versions (client data removed) to [this gist](https://gist.github.com/yourhandle/freelance-agents). Requires n8n 1.12+, OpenRouter API key, and the services above. No warranty, no support—I use these myself and they break when APIs change.

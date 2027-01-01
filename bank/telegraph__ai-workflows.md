# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I used to spend Sunday evenings drowning in administrative sludge. Invoicing, client updates, content calendars, meeting notes, email triage—the kind of work that makes you question your career choices at 8 PM on a weekend.

Then I built a workflow that handles 80% of it. Not with magic. With a specific chain of tools, each doing one thing well, stitched together with clear handoffs.

Here's the exact setup.

## The Core Principle: One Tool, One Job

Most people try to make ChatGPT do everything. Summarize, draft, format, send, track. It fails because context windows bleed and instructions conflict.

My workflow splits across four tools:

**Otter.ai** — meeting transcription. I pay $16.99/month for the Pro plan. It joins Zoom/Teams/Google Meet automatically. Accuracy hovers around 94% for clear audio. I don't take notes anymore.

**Make (formerly Integromat)** — the plumbing. $29/month for the Core plan. 10,000 operations covers my volume. It watches for triggers: new Otter transcript, new email with specific labels, new row in Airtable.

**Claude (Anthropic)** — the reasoning layer. $20/month for Pro. I use it for synthesis: turning raw transcripts into structured summaries, extracting action items, drafting responses. Its 200K context window means I can feed it full project histories.

**Airtable** — the memory. Free tier handles my bases. It stores client contexts, project statuses, template libraries, and the structured outputs from Claude. Everything queryable, linkable, versioned.

## The Actual Flows

### Flow 1: Meeting → Action Items → Task Manager

1. Otter finishes transcript → webhook fires to Make
2. Make sends full transcript + client context (pulled from Airtable) to Claude with this prompt:

> You are a project manager. Extract: (1) decisions made, (2) action items with owners and deadlines, (3) blockers, (4) key context for next meeting. Format as JSON matching this schema: [schema]. Client context: [Airtable record].

3. Claude returns structured JSON. Make parses it, creates Asana tasks with assignees/due dates, updates Airtable project record, emails summary to stakeholders.

**Time saved per meeting:** ~35 minutes of manual note cleanup and task entry.

### Flow 2: Email Triage → Draft Responses

1. Gmail label "Needs Response" applied (via filter or manual) → Make triggers
2. Make pulls thread history (last 10 messages), relevant Airtable client record, relevant project docs
3. Sends to Claude:

> Draft a response to the latest message. Tone: professional but warm. Constraints: [specific constraints from Airtable—e.g., "never commit timelines without checking," "always CC Sarah on budget items"]. Reference: [attached context]. Output only the draft body.

4. Make creates draft in Gmail. I review, edit 10-20%, send.

**Volume:** ~40 emails/week. **Review time:** 2-3 minutes each vs 12-15 minutes drafting from scratch.

### Flow 3: Content Calendar → First Drafts

1. Airtable view "Ready to Write" (status field) → Make scheduled trigger, runs twice weekly
2. For each record: pulls brief, target audience, brand voice doc, 3-5 reference URLs from Airtable
3. Sends to Claude with detailed prompt including negative constraints ("don't use these phrases," "avoid this structure")
4. Make creates Google Doc in client folder, updates Airtable status to "Draft Ready," notifies me in Slack

**Output:** 8-10 article drafts/week. **My edit pass:** 25 minutes/article vs 2.5 hours from blank page.

### Flow 4: Invoice Generation → Send → Track

1. Airtable "Billable Items" view (filtered by date range, status = "Approved") → Make scheduled, runs 1st and 15th
2. Make calculates totals per client, applies rates from Airtable client records, generates PDF via PDFMonkey ($19/month), creates Draft invoice in Xero
3. I review in Xero (2 minutes), approve batch
4. Make watches for "Paid" status in Xero → updates Airtable, triggers thank-you email template

**Time saved:** ~3 hours/month of spreadsheet wrangling and PDF formatting.

## The Numbers

| Task | Before | After | Weekly Savings |
|------|--------|-------|----------------|
| Meeting follow-up | 5 hrs | 1 hr | 4 hrs |
| Email drafting | 6 hrs | 1.5 hrs | 4.5 hrs |
| Content first drafts | 20 hrs | 4 hrs | 16 hrs |
| Invoicing/admin | 1.5 hrs | 0.5 hrs | 1 hr |
| **Total** | **32.5 hrs** | **7 hrs** | **25.5 hrs** |

Realistically, I reclaim about 12 hours. The rest gets reinvested into higher-leverage work—strategy, client calls, business development. The workflow doesn't eliminate work. It shifts the ratio.

## The Honest Limitation

**Context rot.**

Airtable records go stale. Client priorities shift. Brand voice evolves. A prompt that produced perfect drafts in month one drifts by month three because the source context wasn't updated.

I've tried automating context refreshes—quarterly review tasks, webhook triggers on key field changes, even a monthly "audit" prompt that flags discrepancies. None catch everything.

The workaround: I spend 90 minutes every Friday reviewing and updating Airtable records for active clients. It's manual. It's boring. It's the tax you pay for the system working.

If you skip it, the workflow quietly produces plausible-sounding garbage. And plausible garbage is dangerous because you trust it.

## What You Need to Start

Don't build all four flows at once. Pick your highest-volume pain point. For me, it was meeting follow-up.

**Minimum viable stack:**
- Otter ($17/mo) or Fathom (free tier works)
- Make free tier (1,000 ops/mo—enough for one flow)
- Claude Pro ($20/mo) or GPT-4 via API (pay-per-use)
- Airtable free or Notion (whichever you'll actually maintain)

**First week goal:** One flow that saves 2+ hours. Prove it. Then add the next.

The tools aren't the hard part. The hard part is defining

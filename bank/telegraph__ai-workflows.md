# AI workflows

# My AI Workflow for Automated Online Earnings

I remember the first time I let an AI agent handle a client inquiry while I was asleep. It wasn’t magic—it was a chain of tools I wired together myself, and it has been running in the background ever since.

Here is the exact workflow I use, the tools I rely on, and the one trade-off I accept every month.

## The Setup

My goal is simple: capture inbound interest, qualify it with AI, and route qualified leads to a paid offer without manual intervention.

**Tools in the stack:**
- **Make** (automation glue)
- **Airtable** (lead database)
- **OpenAI API** (classification and drafting)
- **Stripe** (payment link generation)
- **Gmail** (outreach)

## Step 1: Capture the Lead

A visitor fills out a short intake form on my site. The form feeds directly into an Airtable base with fields for name, email, budget, timeline, and a free-text question.

I get about 40 submissions per week. Without automation, that is roughly five hours of manual sorting. With this workflow, I touch fewer than ten.

## Step 2: Qualify with AI

When a new record hits Airtable, Make triggers a scenario that sends the free-text response to an AI model with this instruction:

> Classify this lead as Hot, Warm, or Cold. If Hot, draft a one-paragraph reply that includes a payment link template. If Warm, draft a follow-up question. If Cold, mark it for archival.

The model returns a category and a draft message. Make writes both back into the Airtable record.

I set a budget threshold: anything under $500 is automatically classified as Cold unless the timeline is under two weeks. That rule alone filters out roughly half the tire-kickers.

## Step 3: Route to Revenue

For Hot leads, the workflow generates a Stripe payment link and inserts it into the draft email. Make then sends the email through my Gmail account using a send-only alias so it looks like it came from me personally.

Warm leads get a follow-up question drafted in Airtable. I review those once a week and send them manually. Cold leads are tagged and moved to a separate view I check once a month.

## Step 4: Review the Exceptions

I log into Airtable every Monday morning. I scan the Hot queue to make sure the AI did not misread a complex request, and I approve the drafts. This takes about 45 minutes.

The rest of the week, the system runs on its own.

## The Honest Limitation

The workflow breaks when a lead uses heavy slang or asks a multi-part question the model misroutes. I lose roughly 5 to 10 percent of potential leads to false negatives unless I audit the Cold folder weekly. I accept that trade-off because the time saved outweighs the occasional missed opportunity.

If you are building something similar, start with one trigger and one AI decision. Do not try to automate the entire funnel on day one. Add steps only after the first one runs cleanly for a full month.

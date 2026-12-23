# AI agent workflows

# I Replaced 6 Manual Steps With a Single AI Agent Workflow — Here's the Exact Setup

Six months ago I was spending roughly four hours a week on a task nobody on my team wanted: reading incoming support tickets, classifying them, pulling relevant docs, drafting replies, and logging everything to a spreadsheet. It was important, repetitive, and exactly the kind of work that makes you question your career choices at 4 PM on a Tuesday.

I automated it with an AI agent workflow. Not a chatbot. Not a prompt I paste into ChatGPT every morning. An actual multi-step agent that runs on a schedule, makes decisions, calls tools, and hands me a finished result. Here is the exact setup, what broke, and what I'd do differently.

## The workflow I built

The goal: take a batch of new support tickets, triage them, draft responses, and produce a summary digest. One run handles roughly 40-60 tickets in about 90 seconds.

**Tools involved:**
- **n8n** as the orchestrator (self-hosted, so I control the data)
- **OpenAI API** (gpt-4o-mini for classification, gpt-4o for drafting) — yes, mixing models on purpose
- **Help Scout API** for ticket read/write
- **Notion API** for the knowledge base lookup
- **Google Sheets API** for the log
- **Slack API** for the daily digest

## The 5-step agent flow

**Step 1 — Fetch and filter.** A cron node pulls tickets created in the last 24 hours with status "active." A filter node drops anything already tagged "agent-handled" to avoid reprocessing. This single guard rail saved me from a very embarrassing double-reply incident during week one.

**Step 2 — Classification node (the router).** Each ticket gets sent to gpt-4o-mini with a tightly scoped system prompt:

> "Classify this support ticket into exactly one category: billing, technical, account, or general. Output JSON only: {category, confidence, one_sentence_summary}. If confidence < 0.7, set category to 'needs-human'."

This is the brain of the whole thing. The `needs-human` fallback is critical — it's the difference between an agent that helps and an agent that quietly embarrasses you.

**Step 3 — Knowledge retrieval.** Based on the category, the agent queries a Notion database of help articles via the Notion API. I pass the ticket summary as the search query. It returns the top 3 matching articles. If zero results come back, the ticket auto-routes to `needs-human`.

**Step 4 — Draft generation.** gpt-4o takes the ticket, the category, and the retrieved articles, and writes a draft reply. The prompt is very specific:

> "Write a helpful, concise reply (under 150 words). Use only information from the provided articles. If an article doesn't answer the question, say so plainly and offer to escalate. Do not invent features, pricing, or timelines."

That last line — "do not invent" — exists because during testing the model cheerfully told a customer about a discount that did not exist. Lesson learned the hard way.

**Step 5 — Action and logging.** Classified `billing` or `account` tickets get drafted but held for human review (Slack notification with Approve/Reject buttons). `technical` and `general` with confidence above 0.85 get auto-sent. Everything gets logged to Google Sheets: ticket ID, category, confidence, action taken, timestamp.

## What actually went wrong (and how I fixed it)

**Problem 1: Hallucinated policy details.** Early drafts contained confident-sounding but fictional refund timelines. Fix: I added a "source grounding" check — a second gpt-4o-mini call that verifies every factual claim in the draft against the retrieved articles. If any claim isn't supported, the ticket routes to human review. Adds about 2 seconds per ticket. Worth every millisecond.

**Problem 2: Token costs ballooned.** Initially I was sending full help articles (sometimes 3,000+ tokens each) into the context. Monthly API cost hit $140. Fix: I pre-chunked articles in Notion into ~300-token sections tagged by topic, and only retrieve the top 3 chunks instead of full articles. Cost dropped to about $22/month.

**Problem 3: Rate limits on the Help Scout API.** Bulk-processing 60 tickets at once hit the 429 wall. Fix: added a 250ms delay node between ticket fetches and switched to sequential processing instead of parallel. Slower but stable.

## The honest limitation

Here's the trade-off nobody mentions: **this workflow is only as good as your knowledge base.** When I first built it, our Notion docs were a mess — outdated articles, duplicate pages, vague titles. The agent faithfully reproduced that mess into customer-facing replies. I spent two weeks cleaning up the knowledge base before the workflow produced anything I'd actually send. If your docs are garbage, your agent will be a very fast, very confident garbage machine.

## Results after 3 months

- Average handling time per ticket: from ~8 minutes to under 1 minute (review only)
- Auto-sent replies: about 60% of tickets, with zero customer complaints about accuracy
- Weekly time saved: roughly 3.5 hours
- API cost: ~$22/month
- One incident where a ticket about a billing dispute was misclassified as "general" and auto-replied with a generic troubleshooting message. The customer was annoyed. I added a keyword filter for "refund," "dispute," and "chargeback" that forces human review regardless of classification. No repeats since.

## Would I recommend this?

Yes, but start smaller than you think. My first version tried to handle 8 categories, 3 data sources, and approval routing for every ticket. It was brittle and I abandoned it after a week. The version that stuck handles 4 categories and 2 data sources, and it's been running without intervention for four months.

If you're building your first agent workflow: pick one repetitive task, define the fallback cases explicitly, and test on 20 real inputs before letting it touch anything customer-facing. The 80% that works flawlessly is easy. The 20% of edge cases is where the actual engineering lives.

If you've built something similar or hit a wall I haven't mentioned, I'd genuinely like to hear about it. The edge cases are where all the learning happens.

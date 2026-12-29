# Automation tips

# The Automation Stack That Actually Stuck

I've tried building automations in a dozen different tools over the years. Most of them died within a month. The ones that survived share one trait: they solve a problem I felt at least twice a week.

Here's the setup that has survived 18 months without breaking once.

**The core three tools**

1. **n8n** (self-hosted, $0/month) — this is the backbone. I picked it over Zapier because I needed branching logic and didn't want to pay per task. A single Zapier workflow with 4 steps would cost me around $20/month on their Starter plan. n8n on a $5 VPS handles everything.

2. **Notion** — as the data layer. Not a database in the traditional sense, but the API is stable enough that I can read/write rows reliably. I use one database per workflow domain (leads, content, invoices).

3. **Telegram** — as the alert channel. Not Slack. Telegram's bot API is simpler, free, and I can reply to a bot message to trigger the next step. Slack charges per user and the API rate limits bite during bulk operations.

**The three automations I run daily**

**1. Lead capture → qualification → notification**

Trigger: new row in a Notion "Inbound" database.
- Step 1: Extract email domain, check against a blocklist of 200+ free email providers. If blocked, archive.
- Step 2: Hit the Clearbit API for company name, size, funding stage. Cost: $0.10 per lookup, but only on non-blocked leads. Average 12 lookups/week.
- Step 3: If company size ≥ 50 employees, push a Telegram message with a pre-filled response template. If < 50, route to a "nurture" tag.

Time saved: ~45 minutes/day of manual qualification.

**2. Invoice follow-up sequence**

Trigger: Notion "Invoices" row status changes to "Sent".
- Day 3: auto-send a gentle reminder email via Resend.
- Day 7: if status still "Sent", escalate to Telegram with a "call now" button.
- Day 14: if still unpaid, create a task in my task manager.

The branching on status is what made this worth building. Linear reminders annoyed clients who had already paid.

**3. Weekly content repurposing**

Trigger: cron, every Monday 6am.
- Pull the top 3 posts from my site by traffic (via Google Analytics API — this is the only integration that has failed twice due to API changes).
- Feed each to a local LLM (Llama 3.1 8B running on a 3090) to generate 5 social snippets.
- Write snippets to Notion "Drafts" database tagged "needs review".

I review and post manually. The automation stops at draft. This is intentional.

**The honest limitation**

The thing nobody tells you: automations rot. APIs change, tokens expire, Notion renames a property and a workflow silently breaks. My rule now is that every automation must have a failure notification — if it doesn't fire within its expected window, I get a Telegram ping. Without that, I once went 11 days without noticing a broken lead-capture flow. Lost 7 leads.

**What I'd do differently starting over**

Start with one automation. Not three. The compound complexity of debugging three interdependent workflows in week one nearly killed the whole project. Pick the task you hate most, automate it fully including error handling, and only add the next one after a month of zero failures.

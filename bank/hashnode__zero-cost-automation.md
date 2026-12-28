# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use to Automate Work Without Spending Anything

I run several small projects with no automation budget, and the single most useful lesson I learned is that "free automation" is not about finding one magic tool. It is about composing limits. Every free tier has a ceiling, and the trick is stacking tools so their ceilings never overlap with your actual workload.

Here is the stack I rely on, the numbers that matter, and a concrete workflow you can copy.

## What "Zero-Cost" Actually Means

There are three genuinely free categories, and confusing them leads to surprise bills.

1. **Free SaaS tiers** — hosted tools with hard monthly caps. Make's free plan gives 1,000 operations per month across 2 active scenarios with a 15-minute minimum interval. Zapier's free plan gives 5 single-step Zaps and 100 tasks per month with 15-minute polling. These are real limits, not suggestions.
2. **Free infrastructure tiers** — compute you already pay for indirectly. GitHub Actions gives 2,000 minutes per month on private repositories and unlimited minutes on public ones. Oracle Cloud's Always Free tier provides ARM instances that are genuinely permanent, not trial credits.
3. **Open-source self-hosting** — n8n, Activepieces, or Huginn running on hardware you already own (a Raspberry Pi, an old laptop, a free-tier VPS). Unlimited executions, limited only by CPU and memory.

My rule: use free SaaS tiers as glue for low-volume, non-critical steps; use self-hosted tools for anything that runs often or carries business logic.

## The Core Stack

- **Google Apps Script** — free, runs inside Google Workspace. 6 minutes per execution for consumer accounts. Handles Sheet triggers, email sending, and webhooks.
- **n8n (self-hosted)** — unlimited workflows on a machine you control. I run it in Docker on a 4-core ARM instance.
- **Telegram Bot API** — free, generous rate limits, perfect for alerts.
- **Gmail SMTP** — 500 emails per day on consumer accounts, 2,000 on Workspace. Enough for confirmations and digests.
- **Cron** — the original automation tool. Still the most reliable scheduler.

Paid comparison for context: Zapier Starter costs roughly $20 per month for 750 tasks. Make Core costs roughly $9 per month for 10,000 operations. A well-designed free stack comfortably handles 1,000–2,000 actions per month, which covers most solo projects and small business back offices.

## A Concrete Workflow: Form Submission to Confirmation to Alert

This is a real workflow I use for a contact form. Total cost: zero.

**Step 1 — Capture.** A simple HTML form POSTs JSON to a Google Apps Script web app deployed as "Execute as me, anyone can access." No server to maintain.

**Step 2 — Validate and store.** The script checks required fields, appends a row to a Google Sheet, and returns a success response. Apps Script handles this in under a second.

**Step 3 — Confirm to the user.** The same script

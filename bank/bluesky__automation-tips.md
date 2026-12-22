# Automation tips

# The Automation Stack That Actually Saves Me 15 Hours a Week

I used to think automation meant Zapier everything. Then I built a system that broke every time a form field changed. Now I run a different stack entirely.

## The Core Principle

**Automate the decision, not just the task.**

Most people automate data movement. I automate the *if-then* logic that determines whether data moves at all. This cuts 80% of the maintenance burden.

## My Current Stack

**n8n** (self-hosted on a $6/month VPS) — replaces Zapier, Make, and 12 single-purpose tools. Visual workflow builder, runs Python/JS natively, handles webhooks, schedules, and database operations in one place.

**PostgreSQL** — the source of truth. Every automation writes here first. Airtable, Notion, Google Sheets become *views*, not storage.

**Redis** — rate limiting, deduplication, temporary state. Costs pennies on the same VPS.

**Cron + systemd timers** — for the 3 AM jobs that must run. No cloud scheduler dependency.

## A Concrete Workflow: Lead Qualification

1. **Webhook** receives form submission
2. **Function node** runs enrichment (Clearbit API, 98% match rate on business emails)
3. **SQL query** checks: "Have we seen this domain in the last 90 days?"
4. **Branch**: 
   - New domain → create deal in Pipedrive, assign to rep via round-robin table
   - Existing domain → update last_activity, skip CRM creation
5. **Slack notification** with enriched data + "view in CRM" button
6. **Log row** written to `automation_runs` table with status, duration, error details

Runs in 2.3 seconds average. 99.2% success rate over 6 months.

## The Maintenance Reality

**Self-hosting n8n means I own the uptime.** When the VPS reboots for kernel updates, workflows pause. I get a monitoring alert (Uptime Kuma, also self-hosted). Recovery takes 3 minutes. 

Trade-off: I spend ~45 minutes/month on infrastructure instead of $400/month on SaaS subscriptions. For my volume (12K runs/month), the math works. At 100K runs, I'd reconsider.

## What I Don't Automate

- Creative work (writing, design, strategy)
- Relationship conversations
- Anything requiring "I'll know it when I see it" judgment
- One-off tasks under 10 minutes

## Starting Point This Week

Pick **one** repetitive workflow that:
- Runs at least 3x/week
- Has clear pass/fail criteria
- Currently lives in a spreadsheet or manual process

Build it in n8n's cloud free tier first. Move to self-hosted when you hit the execution limit or need private network access.

The goal isn't full automation. It's removing the *boring decisions* so you only make the interesting ones.

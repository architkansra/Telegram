# Zero-cost automation

# How I Automate Real Work for $0/Month (And Where It Breaks)

I run a small consulting practice on the side, and for a long time I assumed automation meant paying for Zapier Pro or hiring someone to build n8n flows. It does not. Almost everything I automate costs me nothing beyond time and a willingness to read documentation. Here is the stack and the three automations that actually changed how my week feels.

## What "zero-cost" really means

Zero-cost is not free in every sense. It costs attention, debugging time, and occasionally a server you already pay for. What it does not cost is a monthly subscription. The building blocks fall into three buckets:

- **Free tiers with hard limits**: Zapier (100 tasks/month), Make (1,000 operations/month), IFTTT (limited applets), Google Apps Script (6 minutes execution per run, 90 minutes/day total).
- **Self-hosted open source**: n8n, Huginn, Activepieces. You bring compute; the software is free.
- **Things you already pay for indirectly**: GitHub Actions free minutes on public repos, cron on a VPS you rent for other reasons, a free-tier cloud function.

The trick is matching the size of the job to the right bucket. A daily digest email is a cron job. A multi-step client onboarding with branching logic is n8n. A one-off "when this form fills, append a row" is Google Sheets + Apps Script.

## The stack I actually use

- **Google Apps Script** for anything living in Google Workspace. It is JavaScript, runs on Google's servers, and the quota is generous for personal use.
- **n8n** self-hosted on a $5/month VPS I already rent for my portfolio site. The automation cost is effectively zero marginal.
- **GitHub Actions** for scheduled scrapers and repo maintenance. Free for public repositories; on private repos the free minutes still cover light usage.
- **cron + a small Python script** on the same VPS for anything that does not need a UI.
- **Webhooks everywhere**. If a service cannot emit a webhook, I usually skip it or replace it.

I do not use Zapier or Make for anything that runs more than a few times a day. Their free tiers evaporate fast, and upgrading to the next tier is rarely justified for a solo practice.

## Automation 1: Inbox triage to task list

I get roughly 40 emails a day, and about 8 need action. Manually scanning is 15 minutes I do not want to spend.

The flow: a Google Apps Script runs every 15 minutes via a time-driven trigger. It searches `label:inbox -label:processed newer_than:1h`, pulls subject + sender + snippet, and applies a simple rule set:

- If sender domain matches a client domain and subject contains "invoice" or "contract" → create a task in Todoist via REST API with due date +2 days.
- If sender is in a "vendors" Google Contacts group → label "waiting-on" and snooze.
- Otherwise → leave alone.

The script writes a `processed` label so it never double-handles. Total execution time per run: under 4 seconds. I built it in one evening. The honest limitation: regex rules rot. Every few weeks a client changes their invoice subject line and I miss one. I now keep a "missed?" folder and review it weekly for 3 minutes. That review is the real cost, and it is small.

## Automation 2: Weekly client report

Every Friday I used to spend 45 minutes pulling numbers from three places: a time tracker CSV, a Stripe export, and a project board. Now it is 90 seconds of my attention.

The flow lives in n8n: a cron trigger at 6:00 AM Friday pulls the time tracker CSV from a shared Drive folder, hits Stripe's API for the week's charges, and queries the project board via its REST endpoint. A Code node joins on client name, a template node renders Markdown, and the result emails me a draft. I read it, tweak two sentences, and send.

Setup took a Saturday afternoon. The build cost was front-loaded; the ongoing cost is near zero. The trade-off: when any of the three APIs changes its auth scheme or field names, the flow breaks and I fix it. That has happened twice in a year, each time 20 minutes. That is the tax of owning the glue yourself.

## Automation 3: Lead capture to follow-up

A simple landing page form (Formspree free tier, 50 submissions/month) posts to a webhook. The webhook lands in an n8n flow that:

1. Writes the lead to a Google Sheet.
2. Sends me a Telegram message with name, email, and one-line intent.
3. If intent contains "audit" or "review", schedules a follow-up email for +3 days via a delayed branch.
4. Adds the contact to a "warm" label in my email client via IMAP.

No Zapier. No paid CRM. The whole thing is maybe 12 nodes. The free tiers cover my volume comfortably; I get 20-40 leads a month.

## Where zero-cost breaks

I would be lying if I said this is frictionless. Three honest failure modes:

**Rate limits and quotas.** Google Apps Script's 6-minute execution cap means a badly written loop dies silently. I learned to batch 50 items per run and use Script Properties as a cursor. The first version of my inbox script hit the cap on a Monday morning backlog and stopped halfway, which meant I trusted it for a week before noticing. Now I log every run's count to a sheet and glance at it.

**Fragility across vendors.** Free tiers change. Formspree tightened its free limit last year; I had to migrate one form. Stripe added a new API version; my report flow needed a field rename. Owned glue requires owned maintenance.

**No support when it breaks.** When a paid Zap fails, Zapier support exists. When my n8n flow fails at 2 AM, it is me and the execution log. For a solo practice this is fine.

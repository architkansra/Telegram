# Zero-cost automation

# Zero-Cost Automation: The System I Use to Remove Repetitive Work

I used to spend roughly six hours a week copying data between tools, sending follow-up emails, and reformatting content for different channels. None of it required judgment. All of it was copy-paste. The fix was not a new app or a paid subscription; it was a rule I still follow: **do not pay for automation until a free version has already proven its value.**

This article is the exact system I use. It is not theoretical. Every tool mentioned has a free tier I have actually run in production.

## The Rule That Keeps Costs at Zero

Before I build anything, I write the workflow on paper in three lines:

1. **Trigger** — what event starts it (a form submission, a new row, a scheduled time).
2. **Action** — what happens next (send email, create task, post message).
3. **Log** — where proof of completion is stored (a spreadsheet row, a database record).

If I cannot describe the workflow in those three lines, it is too complex for a free tier and I break it into smaller pieces. That single constraint has saved me from building brittle automations that silently fail.

## A Real Workflow: Lead Capture to First Reply

This is the automation that removed the most manual work for me. It runs entirely on free tiers.

**Trigger:** Someone submits a contact form (I use Tally, free tier).

**Steps:**
1. Tally sends a webhook to Make (free tier, 1,000 operations/month).
2. Make creates a row in Google Sheets with timestamp, name, email, and message.
3. Make sends me a Discord message with the lead details so I can reply fast.
4. Make sends the submitter a templated confirmation email via Gmail.

**Total build time:** about 40 minutes the first time. **Time saved per week:** roughly 90 minutes of copying and replying.

The honest limitation shows up here: Make's free tier counts each module execution as one operation. A four-step flow burns four operations per lead. At around 250 leads per month, I hit the ceiling. That is the moment I either upgrade or move the flow to self-hosted n8n.

## The Free-Tier Stack I Actually Use

| Tool | Free Limit | Best For |
|------|-----------|----------|
| Make | 1,000 operations/month | Visual multi-step flows |
| Zapier | 100 tasks/month, single-step only | Simple one-trigger-one-action |
| n8n (self-hosted) | Unlimited (you pay hosting) | Complex branching logic |
| GitHub Actions | 2,000 minutes/month | Scheduled scripts, scraping, deploys |
| Google Apps Script | Free with Google account | Sheet/email/drive glue |
| Airtable | 1,000 records/base | Lightweight databases |
| Notion | Free personal workspace | Knowledge base and content calendar |
| Tally | Unlimited forms and submissions | Form capture |

Two notes from experience. First, Google Apps Script has a six-minute execution limit per run, so it is wrong for long jobs but perfect for "send this digest email at 09:00." Second, self-hosted n8n is only truly free if you already run a server; otherwise the cheapest VPS becomes your real cost. I run mine on a low-cost VPS I use for other things, so the marginal cost is zero.

## Where Zero-Cost Breaks Down

This is the part most automation content skips. Free tiers work until

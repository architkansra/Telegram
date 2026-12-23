# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for $0 a Month

I have spent an embarrassing amount of money on automation tools that I used once and forgot about. Zapier bills I didn't notice. Make scenarios that ran up a tab. A $14/month scheduler for a job that took four seconds. At some point I stopped and asked a stupid question: how much of this can I do for literally zero dollars?

The answer turned out to be most of it. Not all of it. Most of it. This is the stack I settled on after deleting every paid tool and forcing myself to rebuild from free tiers only.

## What "Zero-Cost" Actually Means

Zero-cost is not a marketing term. For me it has a strict definition: the total monthly bill is $0, including hosting, including domain, including the thing that triggers the thing. That rules out "free for 14 days" trials and "free tier with a credit card on file." If a service can shut me down or charge me without me opting in, it does not count.

That definition eliminates about half the tools people recommend in automation tutorials. It is also what makes the remaining half worth knowing.

## The Zero-Budget Stack

These are the pieces I use, with their real limits, not the marketing limits:

- **Google Apps Script** — triggered by time or sheet edits. Free with any Google account. Hard limits: 6 minutes per execution, 90 minutes of trigger time per day, 20,000 URL fetches per day. More than enough for 90% of my jobs.
- **Make (free tier)** — 1,000 operations per month, minimum 15-minute scheduling interval. Good for low-frequency glue between apps.
- **Zapier (free tier)** — 100 tasks per month, single-step Zaps only, 15-minute polling. I keep it for one specific integration nothing else supports.
- **GitHub Actions** — 2,000 minutes per month on private repos, unlimited on public. I use it for scheduled jobs that need a real runtime or dependencies.
- **Cloudflare Workers** — 100,000 requests per day free, no credit card required for the free plan. Used as a webhook receiver and a tiny API layer.
- **Cron-job.org** — free cron service with a web UI and email alerts on failure. I use it to ping endpoints that need a reliable external trigger.
- **IFTTT** — free tier allows 2 applets. I use exactly 2, and I am honest with myself that this is the ceiling.

## A Concrete Workflow: From Lead to Notion Row for $0

Here is one pipeline I run end to end with no paid layer, with the actual constraints attached.

**Trigger:** A form submission on a free-tier form builder. The form POSTs a JSON payload to a Cloudflare Worker URL.

**Step 1 — Cloudflare Worker (free).** The Worker validates a shared secret header, then writes the payload to a Google Sheet row using the Sheets API with a service account. Runtime: ~40ms. Cost: $0. If the secret is missing, it returns 401 and logs to a free KV namespace.

**Step 2 — Google Apps Script (free).** A time-driven trigger runs every 5 minutes, reads new rows in the sheet, formats them, and POSTs to a Notion database via the Notion API. The script respects the 6-minute execution ceiling by batching 50 rows per run and tracking a cursor in a hidden sheet column.

**Step 3 — Notification (free).** When a row meets a condition, the script fires a webhook to a Discord channel using a free webhook URL. Discord webhooks have no rate limit worth worrying about at this volume.

**Step 4 — Fallback (free).** If the Apps Script fails, Cron-job.org pings a health-check endpoint on the Worker every 15 minutes. The Worker checks the sheet cursor timestamp; if it is older than 20 minutes, it sends a Discord alert. I get paged on my phone for free.

Total throughput I have observed: roughly 300 leads per day before I start bumping against the Apps Script URL-fetch quota. That is not infinite, but it is more than my actual volume by an order of magnitude.

## The Honest Limitation

Here is the trade-off I will not pretend away: zero-cost automation is operationally fragile in ways paid tools are not.

When a paid SaaS breaks, there is a status page, a support chat, and a SLA with a number on it. When my free stack breaks, it is usually me at 11pm reading a Cloudflare error log that says "Error 1015: rate limited" because I miscounted my own requests. Free tiers do not come with support. They come with documentation and a community forum that may or may not have answered your exact question.

The second cost is time. I spent roughly four weekends building and hardening this stack. A paid Zapier plan would have gotten me 80% of the way there in an afternoon. I chose the zero-cost route because I wanted to learn the underlying mechanics and because my margins are thin. If your time is billable at a high rate, the math flips. Zero-cost is not free; it is a transfer of payment from money to attention.

## The Rule I Follow Now

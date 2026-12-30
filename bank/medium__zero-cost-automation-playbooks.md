# Zero-cost automation playbooks

# The Zero-Cost Automation Playbook I Actually Run

I've spent the last few years building automations for clients and side projects, and I've learned that the most valuable ones cost nothing to operate. Not "cheap." Nothing. Here's the exact playbook I use, the tools I stack, and where it quietly breaks.

## What "Zero-Cost" Really Means

Free automation isn't about finding magic tools. It's about composing free tiers that never overlap in their limits. Each tool has a ceiling; the trick is keeping your usage under every ceiling simultaneously. My working rule: if a workflow touches more than 200 records a month, I redesign it before I build it.

## My Core Stack (All Free Tiers)

- **Make (formerly Integromat):** 1,000 operations per month on the free plan. One "operation" is one module run, so a 4-step scenario consumes 4 operations per trigger.
- **n8n (self-hosted):** Unlimited executions if you run it on a free VPS or your own machine. I use the $0 Oracle Cloud Always Free tier for one instance.
- **Google Sheets:** Acts as my database. 5 million cells per spreadsheet, which is more than enough for lead lists and logs.
- **Airtable free tier:** 1,000 records per base. I use it only for small curated datasets, never for logs.
- **Gmail + Google Apps Script:** Free, and Apps Script gives you 6 minutes of execution time per trigger, which is plenty.
- **Telegram Bot API:** Free, instant, and I use it as my notification layer instead of paid SMS.

## Playbook 1: Lead Capture to Notification

This is the one I build most often. Someone fills out a form; within seconds I get a Telegram message with the details, a row lands in Sheets, and a welcome email goes out.

**Steps:**

1. Form submit (Google Forms or Tally free tier) triggers a webhook.
2. Make scenario receives payload, writes a row to Google Sheets via the Google Sheets module.
3. Same scenario posts to a Telegram bot using the HTTP module — no paid connector needed.
4. A second Make scenario (or Apps Script time-driven trigger) sends the welcome email through Gmail's SMTP.

**Cost:** $0. **Operations per lead:** ~3 in Make. At 300 leads/month, that's 900 operations — under the 1,000 ceiling with room to spare.

## Playbook 2: Content Repurposing Queue

I write long-form pieces, then need them sliced into short posts. I never pay for a scheduling tool.

1. Drop the finished article into a specific Google Drive folder.
2. Apps Script watches the folder on a 10-minute trigger, reads the doc, and splits it into paragraphs.
3. It pushes each chunk into a "queue" tab in Sheets with a status column.
4. A second script runs hourly, picks the next "queued" row, formats it, and posts to a webhook (Buffer's free tier or a direct platform API).
5. Status updates to "posted" with a timestamp.

**Cost:** $0. **Limitation:** Google Drive triggers via Apps Script poll, not push, so there's a delay of up to 10 minutes. For most content, that's fine.

## Playbook 3: Inbox Zero for Receipts

Receipts arrive by email. I used to sort them manually.

1. Gmail filter labels anything with "receipt" or "invoice" into a folder.
2. Apps Script runs every morning, reads unread emails in that label, extracts sender, amount (via regex on the body), and date.
3. Writes a row to a Sheets "expenses" tab.
4. Marks email as read.

**Cost:** $0. **Regex caution:** Amounts appear in inconsistent formats. I handle three patterns: "$12.50", "12.50 USD", and "Total: 12.50". Anything else lands in a "review" column for manual cleanup.

## Playbook 4: Price Monitoring

I track prices on a handful of products I buy regularly.

1. n8n self-hosted runs a cron every 6 hours.
2. HTTP Request node fetches the product page.
3. HTML Extract node pulls the price element (CSS selector).
4. Compare to last stored value in a SQLite node (n8n has built-in SQLite).
5. If dropped by more than 5%, send Telegram alert.

**Cost:** $0. **Fragility:** If the site changes its markup, the selector breaks silently. I added a "last successful scrape" timestamp column; if it's older than 24 hours, the workflow sends me an alert that the scraper itself is broken.

## The honest limitation

Free tiers don't just have caps — they have **reliability ceilings**. Make's free scenarios can be paused after 60 days of inactivity. Google Apps Script quotas reset daily but a single runaway loop can exhaust your 6-minute budget and kill every other script. n8n self-hosting means you're also the on-call engineer; when the Oracle instance reboots, your automations stop until you restart them. I've lost data to all three.

My honest advice: build the zero-cost version first, run it for 30 days, and measure actual usage against the caps. Only upgrade the specific bottleneck. Most workflows never outgrow free. The ones that do usually pay for themselves by then.

## What I'd skip

- IFTTT's free tier is too limited now for anything serious.
- Zapier's free plan (100 tasks/month, 5-step max) is fine for one simple workflow, but I hit the ceiling fast.
- Anything requiring OAuth with "enterprise" scopes usually forces a paid tier.

## Closing

The hardest part of zero-cost automation isn't the tools. It's the discipline to keep volume low and design around caps instead of through them. Start with Playbook 1. It'll pay for itself in the first week, even if the only currency is your own hours back.

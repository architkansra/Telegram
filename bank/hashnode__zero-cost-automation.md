# Zero-cost automation

# Zero-Cost Automation: How I Wired Up My Whole Workflow for $0/Month

I run a small content-and-tools side business, and for a long time I told myself I needed paid automation to look professional. I didn't. The stack I use costs exactly zero dollars per month, and it handles lead capture, content distribution, uptime checks, and a weekly digest. Here's the exact setup, the numbers, and the one trade-off I wish someone had warned me about.

## What I actually automated

Before listing tools, the point is the outcome. My automation layer does four things, all unattended:

1. Capture form submissions and write them to a Google Sheet within seconds.
2. Send me a daily email digest of new rows, flagged by keyword.
3. Republish a shortened version of each new blog post to two social channels.
4. Ping a health-check URL every 15 minutes and email me only if it fails 3 times in a row.

Nothing fancy. The value is that I stopped doing these by hand, which was roughly 4–6 hours a week.

## The stack and its free limits

I deliberately chose tools with generous free tiers or genuinely free self-hosting, and I sized each job to stay inside the limits.

- **Google Apps Script** — free with any Google account. Runs on time-based triggers. I use it for the daily digest and for the dedup logic.
- **Make (formerly Integromat)** — free tier gives 1,000 operations per month. I use it only for the form-to-sheet pipe, which burns ~60 ops/month.
- **n8n (self-hosted)** — open source, free to run. I host it on the always-free tier of Oracle Cloud (2 OCPUs, 12 GB RAM, enough for n8n plus a Postgres database). It handles social republishing and the health-check loop.
- **GitHub Actions** — 2,000 minutes/month free on private repos, 60,000 on public. I use a public repo for a nightly link-checker cron.
- **Beehiiv / ConvertKit free tiers** — for the email side, free up to 2,500 subscribers on ConvertKit, 2,500 on Beehiiv. I'm under both.

Total monthly cost: $0. I do pay $9/year for a domain, but that's not automation.

## The one workflow worth copying: form → sheet → digest

This is the piece that saved the most time, and it's the easiest to reproduce.

**Step 1 — Capture.** A Tally form posts a webhook. Tally's free tier allows unlimited forms and submissions, which is the reason I picked it over Typeform's capped free plan.

**Step 2 — Route.** Make receives the webhook, normalizes three fields (name, email, message), and appends a row to Google Sheets. Mapping takes about 4 minutes to set up; the only gotcha is that Make wants the sheet to already have header row A1:C1 or it silently fails.

**Step 3 — Dedup.** A Google Apps Script runs at 07:00 daily, reads the last 24 hours of rows, and skips any email already seen in the previous 7 days. I keep a hidden "seen" column rather than a separate table — simpler, fewer moving parts.

**Step 4 — Digest.** The same script builds a plain-text email and sends it via `MailApp.sendEmail`. Plain text on purpose: it lands in the primary inbox more reliably than HTML templates, and it's faster to scan.

**Step 5 — Alert.** If a row contains the word "urgent" or "press", the script sends an immediate separate email. That rule alone caught two real opportunities I would have missed in a daily batch.

## The health-check loop (and why it's not "set and forget")

n8n runs a workflow every 15 minutes: HTTP Request node hits my endpoint, IF node checks status code is 200, and only on failure does it increment a counter in Postgres. A third failure within 60 minutes triggers an email. The 3-strike rule is the whole point — without it, you get alert fatigue and start ignoring the emails within a week.

## The honest trade-off

Here it is: **free automation is cheap in money and expensive in maintenance.** Every one of these tools changes its free tier without warning. Make cut its free operations once already. Oracle's always-free instances occasionally get reclaimed. GitHub Actions minutes are fine until a workflow hangs and burns 200 minutes overnight.

So I keep a single document — a one-page "automation inventory" — listing each workflow, which account owns it, the free limit, and the date I last checked it. I review it once a month. That review takes 20 minutes and has saved me from two silent failures where a free tier quietly changed.

If I had to pay for one thing, it would be a cheap uptime monitor (around $5–7/month) just to get paged properly instead of relying on email. Everything else, I'd keep free.

## Closing

Zero-cost automation is real, but it's a discipline, not a product. Pick tools whose free limits are 10x your actual usage, build the boring dedup and alerting logic first, and keep an inventory. Do that and $0/month will carry you further than you'd expect.

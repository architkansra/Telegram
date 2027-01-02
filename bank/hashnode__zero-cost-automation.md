# Zero-cost automation

# Zero-Cost Automation: The Systems I Run for $0/Month

I run my entire solo operation on free tiers. Not because I'm cheap—because most paid automation tools are just wrappers around APIs that have generous free limits, and the real cost is the afternoon you spend wiring them together. This is the exact stack and the four automations I use, with the numbers that matter.

## What "zero-cost" actually means

It doesn't mean zero effort. It means zero recurring subscription. Every tool below has a free tier with a hard limit (API calls, executions, or rows). My automations stay under those limits by design, and I revisit them when I grow past a threshold. The trade-off is maintenance: free tiers change, and I check them quarterly.

## The free stack

- **n8n (self-hosted)** — runs on a free Oracle Cloud VM (Always Free tier: 1 OCPU, 1GB RAM). Unlimited executions, no per-task billing.
- **Google Sheets** — database for small datasets (< 5,000 rows).
- **Gmail + Google Apps Script** — email triggers and parsing.
- **Buffer free plan** — 3 social channels, 10 scheduled posts per channel.
- **Telegram Bot API** — free, unlimited messages to yourself.
- **Make.com free tier** — 1,000 ops/month as a backup for quick wins.
- **GitHub Actions** — 2,000 minutes/month on private repos.

Total monthly cost: $0. The Oracle VM is the only piece that requires a credit card on file (for verification), but it bills $0.

## Automation 1: Email triage and auto-drafts

**Problem:** ~40 emails/day, half need a one-line reply.

**Flow:** Gmail label "needs-reply" → Apps Script (runs every 15 min via trigger) → extracts sender, subject, snippet → POSTs to n8n webhook → n8n calls OpenAI API (paid per token, ~$0.02/day, technically not zero—I eat this cost; replace with local Ollama if you want true zero) → draft reply lands in Gmail Drafts → Telegram ping with link.

**Time saved:** ~45 min/day. I still review every draft; nothing sends automatically.

**Limit to respect:** Gmail API quota is 250 quota units/user/second. Polling every 15 min with label filtering stays well under.

## Automation 2: Cross-posting one piece of content

**Problem:** Writing a post once and manually reformatting for 3 platforms.

**Flow:** I write in Notion (free). On status change to "Published", a Notion webhook → n8n → reformats per platform (LinkedIn: longer, 3 hashtags; X: 280 chars + thread splitter; Mastodon: full text) → Buffer API → scheduled slots.

**Time saved:** ~30 min/post. I publish 2–3x/week.

**Limit:** Buffer free = 10 queued posts per channel. I cap at 8 to leave headroom.

## Automation 3: Invoice and expense capture

**Problem:** Receipts scattered across email and WhatsApp.

**Flow:** Forward receipt email to a dedicated address → Apps Script parses amount, vendor, date via regex → appends row to Google Sheet → if amount > $50, Telegram alert. Monthly: a second script sums by category and writes a summary tab.

**Time saved:** ~2 hours/month at tax time.

**Limit:** Apps Script execution limit is 6 min/run. My parsing runs in ~4 seconds.

## Automation 4: Content repurposing pipeline

**Problem:** One long-form post should become 5 short assets.

**Flow:** Paste URL into a Telegram command → n8n fetches the page → LLM splits into 5 angles → generates: 1 carousel outline, 2 short posts, 1 quote graphic text, 1 email newsletter snippet → drops all into a Google Sheet row → I review and schedule.

**Time saved:** ~1.5 hours per long post.

## The honest trade-off

The maintenance tax is real. In one quarter I had: Oracle VM reboot after a kernel update (30 min to restore), Buffer API change breaking my scheduling (1 hour to fix), and Google Sheets API quota hit during a bulk import (had to add exponential backoff). That's ~3 hours of unplanned work.

Paid tools like Zapier absorb that for you. If your time is worth >$30/hour and you run more than 5 automations, the math flips. I stay on free tiers because my automations are stable and I enjoy the tinkering—but I'd never recommend this to a client who needs reliability guarantees.

## Getting started in one afternoon

1. Spin up the Oracle Cloud free VM (budget 45 min for account verification).
2. Install n8n via Docker: `docker run -d --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n`
3. Pick ONE automation. I suggest email triage—it has the clearest before/after.
4. Build it end-to-end before adding the next. Debugging 4 half-built flows is worse than 1 finished one.
5. Set a monthly calendar reminder to check API status pages for your stack.

Start small. The goal isn't a fancy dashboard; it's getting one hour back, permanently.

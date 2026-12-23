# Automation side hustles

# How I Built Three Automation Micro-SaaS Products That Pay My Mortgage

I didn't set out to build a portfolio of automation tools. I set out to stop doing the same manual tasks for clients who kept asking for the same things.

Three years later, three small products cover my mortgage payment. Here's exactly how each one works, what it earns, and what I'd do differently.

---

## Product 1: Invoice Parser → Accounting Software Sync

**The problem:** A bookkeeping client sent me 40-60 PDF invoices monthly. Their accountant needed them in QuickBooks. I was manually typing line items.

**The build:** Python + pdfplumber for extraction, regex for vendor/date/amount/line-items, QuickBooks Online API for push. Hosted on a $5 DigitalOcean droplet with a cron job running 6 AM daily.

**Revenue:** $480/month from 4 clients at $120/month each. One client pays $200 because they have 200+ invoices/month.

**Stack details:**
- `pdfplumber` > PyPDF2 for table extraction accuracy
- QuickBooks OAuth2 token refresh handled by a 40-line wrapper I wrote
- SQLite for idempotency keys (prevents duplicate invoices on re-runs)
- 94% extraction accuracy on first pass; the rest go to a manual review queue

**The trade-off:** PDF formats break extraction. A vendor changes their template and I spend 30 minutes updating regex. I charge enough to absorb this, but it's not passive.

---

## Product 2: Etsy Order → Printful + Google Sheets Dashboard

**The problem:** A jewelry seller manually copied 15-25 orders daily from Etsy to Printful, then updated a spreadsheet for their virtual assistant.

**The build:** Etsy webhook → Cloudflare Worker (free tier) → Printful API → Google Sheets API. The worker validates SKU mapping, handles variant mismatches, logs failures to a Discord webhook.

**Revenue:** $320/month from 2 sellers at $160/month. One churned after 8 months when they switched to Shopify.

**Stack details:**
- Cloudflare Workers: 100k requests/day free, sub-50ms latency
- Printful's rate limit: 100 req/min — I batch with 500ms delays
- Google Sheets as "database" because the sellers already lived there
- Idempotency via Etsy receipt ID stored in Workers KV

**The limitation:** Etsy's webhook reliability is ~99.2%. Missed orders require a daily reconciliation cron. I built a "replay last 7 days" button in the admin panel for this.

---

## Product 3: Notion Content Calendar → Multi-Platform Publisher

**The problem:** A content agency managed 12 clients in Notion. Their team manually copied posts to Buffer, Later, and Meta Business Suite.

**The build:** Notion webhook (via Pipedream, $19/mo) → content normalization → platform-specific formatters → respective APIs. Posts schedule at the time specified in Notion's "Publish Date" property.

**Revenue:** $650/month from 3 agencies. Pricing: $150 base + $50/client beyond 3.

**Stack details:**
- Pipedream handles Notion's flaky webhooks and retry logic
- Platform formatters: 200 lines each for character limits, hashtag handling, image aspect ratios
- Notion relation properties map to client workspaces — one database, multiple outputs
- Failed publishes create a Notion task assigned to the account manager

**Honest constraint:** LinkedIn's API requires organization admin approval per client. Onboarding takes 2-3 days of back-and-forth. I document this upfront now.

---

## What I'd Tell Someone Starting Today

**Charge monthly, not per-task.** Per-task sounds safer but creates unpredictable revenue and incentivizes you to avoid volume. Monthly aligns you with the client's growth.

**Build for one specific person first.** All three products started as internal tools for a single client. I productized only after they'd used it for 60+ days without me touching it.

**Instrument everything.** Every product has:
- Daily success/failure counts in a private Grafana dashboard
- Slack alerts on >5% failure rate
- Monthly revenue per client in a Notion table I review quarterly

**The real limitation nobody mentions:** Client churn hurts more than technical debt. Losing one $160/month client means finding a new one *and* rebuilding trust. I now require 3-month minimum contracts with 30-day cancellation notice.

---

## Numbers Summary

| Product | Monthly Revenue | Clients | Infra Cost | My Time/Month |
|---------|----------------|---------|------------|---------------|
| Invoice Parser | $480 | 4 | $12 | 2-3 hrs |
| Etsy→Printful | $320 | 2 | $0 | 1 hr |
| Notion Publisher | $650 | 3 | $29 | 4-5 hrs |
| **Total** | **$1,450** | **9** | **$41** | **7-9 hrs** |

---

## The Part That Doesn't Scale

I still handle support personally. When a client's Notion workspace breaks because they renamed a property, I fix it. When Printful changes their API, I patch the worker. This is 90% of the work and why I'll never have 100 clients.

But $1,450/month for 9 hours of maintenance? I'll take that trade-off.

---

*Want the repo templates? I've open-sourced the core patterns at github.com/[username]/automation-starters — MIT licensed, no warranty, use at your own risk.*

# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've built three automation side projects that now generate between $400–$2,200 monthly with roughly five hours of maintenance per month combined. None of them required venture funding, a co-founder, or quitting my day job. Here's what worked, what didn't, and the specific stack I'd use if I started over today.

## The Three Projects

**1. PDF Invoice Parser for Freelance Designers** ($1,800/mo)
A designer friend complained about manually entering invoice data into QuickBooks. I built a wrapper around `pdfplumber` + `regex` that extracts line items, converts to CSV, and emails it to them. Charges $29/mo per seat. 42 paying users. Costs $12/mo on a $5 DigitalOcean droplet + $7 SendGrid.

**2. Shopify Order Sync for Etsy Sellers** ($2,200/mo)
Multi-channel sellers hate copy-pasting orders. This polls Shopify's REST API every 15 minutes, transforms to Etsy's format, pushes via their API. $49/mo. 38 users. Runs on Railway ($20/mo) with a PostgreSQL add-on ($9/mo).

**3. Airtable → Notion Sync for Content Teams** ($400/mo)
Niche but sticky. Bi-directional sync for specific field types. $19/mo. 18 users. Runs entirely on GitHub Actions (free tier) + a $5/mo Supabase instance for state.

## The Stack I'd Choose Again

| Layer | Tool | Why |
|-------|------|-----|
| Hosting | Railway / Fly.io | Zero-config deploys, pay-for-what-you-use |
| Database | PostgreSQL (Supabase/Neon) | JSONB columns handle messy API payloads |
| Queue | Redis + BullMQ | Retries, backoff, visibility into stuck jobs |
| Scheduling | Cron on the worker itself | Simpler than separate scheduler services |
| Monitoring | Healthchecks.io + Sentry | $0–$26/mo, catches silent failures fast |
| Billing | Stripe Billing Portal | Handles proration, cancellations, invoices |

## The 6-Week Build Cycle I Actually Use

**Week 1: Ugly Prototype**
Hardcode one user's credentials. Make it work for exactly their data. No auth, no UI, just a script that runs and produces the right output. Deploy to Railway. Give them the URL.

**Week 2: Hardening**
Add retries with exponential backoff. Handle rate limits (Shopify: 2 req/sec, Etsy: 1 req/sec). Log every API call with request/response bodies to a `debug_logs` table. This saves weeks of "it worked yesterday" debugging.

**Week 3: Multi-tenancy**
Add `account_id` to every table. Build a minimal admin dashboard (I use AdminJS on Express) to see who's active, last sync status, error counts. Stripe webhook → create account row → generate API key for them.

**Week 4: Onboarding Flow**
OAuth for Shopify/Etsy/Notion. Store encrypted tokens (libsodium via `tweetnacl`). Self-serve setup: they connect, pick fields to sync, hit "Test Sync," see results, then "Go Live."

**Week 5: Billing + Email**
Stripe Subscription + Customer Portal. Three transactional emails: welcome, sync failed (with retry link), invoice paid. SendGrid templates, zero marketing fluff.

**Week 6: Documentation + Launch**
Notion page with: setup video (Loom, 3 min), FAQ, known limitations, changelog. Post in 2–3 relevant communities (Reddit, Discord, Indie Hackers). First 5 users get 50% off forever.

## Numbers That Matter

- **Time to first dollar:** 11 days (Invoice Parser), 19 days (Shopify Sync), 34 days (Airtable Sync)
- **Churn:** 3.2% monthly average across all three
- **Support load:** ~2 emails/week total, mostly "how do I change my mapped fields?"
- **Biggest cost:** My time debugging webhook signature verification (Shopify HMAC, Etsy OAuth state parameter)

## The Honest Trade-off

**You own the integration maintenance burden forever.**

APIs change. Shopify deprecated their REST Admin API in favor of GraphQL — that was a two-week rewrite. Etsy changed their OAuth flow and broke 12 users' connections overnight. Notion's API still doesn't support webhooks, so I poll every 5 minutes and burn through rate limits.

If you stop maintaining, the product rots. There's no "feature complete" with third-party integrations. Budget 20% of your ongoing time for "API broke again" work.

## What I'd Skip Next Time

- Custom admin dashboards (AdminJS or Forest Admin saves days)
- Building your own auth (Clerk or Supabase Auth, even for B2B)
- Supporting more than 2 platforms per product — each additional API multiplies edge cases
- Free tiers — they attract tire-kickers who file support tickets but never convert

## Start Small, Charge Early

Pick one painful manual workflow you've personally watched someone do. Build the ugliest version that solves it. Charge $19–$49/mo. Talk to the first 10 users weekly. Kill it or double down at $500 MRR.

The market for "boring automation that saves 10 hours a week" is wider than you think. It just doesn't look like a startup.---  
*Originally published on [dev.to](https://dev.to). No dates, no hype — just systems that keep running.*

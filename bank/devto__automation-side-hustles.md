# Automation side hustles

# How I Built a $2,400/Month Automation Side Hustle Without Writing Code for Clients

Three years ago I was manually copying CSV exports from Shopify into Google Sheets for a friend's jewelry business. Every Monday. Forty-five minutes of my life I'll never get back. That's when I realized: if I'm doing this repeatedly, someone else is too—and they'll pay to stop.

## The First Paid Automation

My first real client was a real estate agent drowning in lead follow-up. She got 15–20 new leads weekly from Zillow, Realtor.com, and her website. Each one needed: CRM entry, welcome email, task creation for day-3 follow-up, and a Slack notification to her assistant.

I built it in Zapier over a Saturday. Three zaps, 12 steps total. She paid $300 setup + $97/month maintenance. That $97 covered my Zapier Professional plan ($49) with margin left over.

**The math:** 45 minutes setup time per new client after the first. $97/month × 12 months = $1,164 annual recurring per client. Five clients = $5,820/year for roughly two hours of monthly maintenance.

## What I Actually Sell

Not "automation." Business owners don't wake up wanting automation. They wake up wanting:
- Fewer missed follow-ups
- Faster invoice processing
- Inventory that updates itself
- Client onboarding that happens while they sleep

I package by outcome, not tool. "Automated lead-to-close pipeline for real estate agents" sells. "Zapier expert available" doesn't.

## My Current Stack (And Why)

**Zapier** — Still the fastest for prototyping. 6,000+ app connections. Professional plan at $49/month handles 2,000 tasks. I've never hit the limit on a client account.

**Make (formerly Integromat)** — When logic gets complex: routers, iterators, error handling, data transformation. Visual scenario builder beats Zapier's linear flow for anything with branching. $29/month for 10,000 operations.

**Airtable** — The database layer. Clients can see their data, I can build interfaces. $24/user/month on Pro. I use one base per client, shared workspace.

**Google Workspace** — Sheets for quick logs, Docs for generated contracts, Gmail for triggered emails. Free tier covers most client needs.

**n8n (self-hosted)** — For the two clients who need on-premise data handling. Runs on a $5 DigitalOcean droplet. Zero monthly SaaS cost after setup.

## Pricing Model That Works

| Tier | What's Included | Price |
|------|-----------------|-------|
| Audit | 60-min loom review of their current workflow + 3 quick wins | $197 |
| Build | 1–3 zaps/scenarios, documented, 30-day support | $500–$1,500 |
| Maintain | Monitoring, updates when APIs change, quarterly review | $97–$297/mo |

The audit pays for my discovery time. The build covers development. Maintenance is pure margin—usually 15 minutes/month per client checking logs.

## Finding Clients Without Cold Outreach

1. **Upwork** — Search "Zapier" or "Make automation." Filter: hourly >$50, job success >90%. Send 3–4 proposals weekly. Close rate ~15%. Not glamorous but reliable.

2. **Industry Facebook groups** — "Shopify Store Owners," "Real Estate Tech Stack," "Agency Owners." Answer questions. When someone posts "how do I automatically...", reply with a 2-minute Loom showing the solution. They DM you.

3. **Referral flywheel** — Every maintenance client gets: "If you know someone struggling with [specific problem], send them my way. I'll credit you one free month." Two clients came from this last quarter.

## The Honest Limitation

**API changes break things.** Shopify deprecated their REST Admin API in favor of GraphQL. Three client zaps stopped working overnight. Zapier updated their app in 48 hours, but I had to manually re-authenticate each client account.

Now I budget 2 hours/quarter per client for "platform drift"—API updates, authentication changes, deprecated endpoints. It's invisible work clients don't see but would scream about if missing.

## A Typical Tuesday

- 8:30 AM: Check n8n logs on DigitalOcean (2 minutes)
- 9:00 AM: Build new Airtable interface for client #4's inventory sync (90 minutes)
- 11:00 AM: Loom walkthrough for client #7's new lead routing logic (15 minutes record + 10 minutes edit)
- 1:00 PM: Upwork proposal for "automate QuickBooks invoices from Stripe" (20 minutes)
- 2:00 PM: Quarterly review call with maintenance client #2 (45 minutes)
- 3:30 PM: Document the Stripe→QuickBooks pattern for reuse (30 minutes)

Billable: ~4 hours. The rest is business admin, learning, or walking the dog.

## What I'd Tell My Day-One Self

Charge more. My first maintenance client paid $47/month. Same workload as the $297 client. The difference? The $297 client had a clearer problem statement and trusted the outcome.

Start with one vertical. I did real estate, then e-commerce, then agencies. Each vertical taught me patterns I could template. The third real estate client took 90 minutes instead of 6 hours.

Document everything. Not for clients—for you. My Notion workspace has 47 reusable patterns: "Shopify→Airtable inventory sync," "Typeform→HubSpot→Slack lead routing," "Stripe→QuickBooks invoice creation." Copy-paste, tweak credentials, deploy.

## The Numbers Today

- 8 maintenance clients × $197 avg = $1,576/month recurring
- 2–3 build projects quarterly × $1,200 avg = ~$800/month averaged
- 4 audits/month × $197 = $788/month
- **Total: ~$3,164/month gross**
- Tools: $142/month (Zapier, Make, Airtable, n8n hosting)
- **Net: ~$3,000/month for 35–40 hours**

Not passive. Not "make money while you sleep." But it's mine, it's portable, and it compounds. Every pattern I

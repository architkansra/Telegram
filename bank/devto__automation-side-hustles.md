# Automation side hustles

# How I Built a $2,400/Month Automation Side Hustle Without Quitting My Day Job

The first script I sold was a 47-line Python file that scraped a supplier's inventory page and pushed stock levels to a Google Sheet. The client, a dropshipper in Ohio, paid $300. It took me three hours to write, including the time I spent figuring out their CSS selectors.

That was four years ago. Since then I've built and sold 23 automation projects. Twelve are still running and paying me monthly. The other eleven either got replaced by native features or the clients ghosted. Here's what actually works.

## The Market That Exists (And The One That Doesn't)

Most developers chase "SaaS ideas" — build a product, find customers, handle support, churn, billing. That's a business, not a side hustle. The automation market is different: businesses have repetitive manual work *right now* and they'll pay to make it stop.

Three categories consistently pay:

**Data movement between closed systems** — Shopify to Airtable, HubSpot to Notion, QuickBooks to Google Sheets. No APIs, or APIs that don't talk to each other. I charge $500–$2,000 one-time plus $100–$300/month for maintenance.

**Report generation that requires human judgment** — "Every Friday I download 12 CSVs, filter them in Excel, make a pivot table, screenshot the chart, paste it into PowerPoint, email it to leadership." That's a $1,500–$3,000 project.

**Browser automation for legacy portals** — Government sites, old ERPs, carrier tracking pages with no API. Selenium/Playwright scripts running on a $5 DigitalOcean droplet. $800–$2,500 one-time.

What doesn't sell: "I'll automate your social media posting" (saturated, low value), "AI content generation" (clients expect $50/month for unlimited), generic "I'll write Python scripts" (no one buys code, they buy outcomes).

## My Stack (Boring On Purpose)

```
Language: Python 3.11
Browser: Playwright (headless Chromium)
Scheduling: cron on Ubuntu 22.04 droplet ($6/mo)
Secrets: .env file, never committed
Logging: structlog to rotating files + Discord webhook for alerts
Monitoring: Uptime Kuma (self-hosted) + custom health endpoint
Deployment: git push → GitHub Action → SSH → systemctl restart
```

I tried n8n, Zapier, Make, Pipedream. They're great for prototypes. Clients eventually hit a limit — rate limits, missing actions, pricing tiers — and ask me to "just code it." So I start with code.

**One concrete example:** A client needed daily inventory sync from a NetSuite instance with no public API to their Shopify store. NetSuite has SuiteTalk (SOAP) but their IT department wouldn't enable it. I wrote a Playwright script that logs into the NetSuite UI, navigates to the saved search, exports CSV, parses it, hits Shopify's REST API. Runs at 3 AM. Costs $6/month in hosting. Client pays $200/month. I spend maybe 20 minutes a quarter on it — usually a selector change when NetSuite updates their UI.

## Finding Clients Without Cold Email

I don't do Upwork, Fiverr, or cold outreach. Three channels work:

**1. "I automate X" posts in niche communities** — Not "I write automation." Specific: "I automate Shopify ↔ NetSuite inventory sync." Post in r/shopify, r/netsuite, relevant Discords, Slack groups. One post every 6–8 weeks. I've gotten 17 projects this way.

**2. Referral flywheel** — Every delivered project ends with: "If you know anyone else drowning in manual spreadsheet work, I'd appreciate an intro." I pay $100 referral bonus (Amazon gift card) for any signed project. Cost me $1,200 total, brought $31,000 in revenue.

**3. "Fix my broken Zap" calls** — People post in automation communities: "My Zapier workflow keeps failing on step 4." I reply: "Happy to take a look, no charge for diagnosis." 40% convert to paid rebuilds. I charge $500–$1,500 to replace the Zap with code they own.

## Pricing Model That Survives Scope Creep

**Discovery call (free, 30 min)** — I map the manual process: every click, every decision point, every exception. I record it (with permission). This becomes the spec.

**Fixed-price build** — $1,500–$5,000 depending on complexity. Includes: script, deployment, documentation, 30 days warranty. 50% upfront, 50% on delivery.

**Monthly maintenance retainer** — $100–$300/month. Covers: hosting, monitoring, selector fixes, API version bumps, minor logic changes (< 2 hours/month). Major changes = new quote.

**Kill clause** — Either party can cancel maintenance with 30 days notice. I hand over the repo, droplet access, credentials. No lock-in.

This model means I never argue about "is this a bug or a feature request." If it takes > 2 hours, it's a new quote. Clients accept this because they've already been burned by hourly billing elsewhere.

## The Honest Limitation

**You are the bus factor.**

Every script runs on my infrastructure, monitored by my alerts, maintained by my context. If I get hit by a bus (or burn out, or take a three-month hiking trip), 12 clients have broken automations. I've documented everything — runbooks, credential locations, deployment steps — but documentation rots. The only real mitigation is keeping the client list small enough that I could hand it all to another developer in a weekend.

I cap at 15 active maintenance clients. Currently at 12. When I hit 15, I stop taking new maintenance work until someone churns. This caps income but preserves sanity. The trade-off is deliberate: I'd rather make $2,400/month reliably than $5,000/month with pager duty anxiety.

## What a Typical Month Looks Like

- **Week 1:** One new build project (15–20 hours). Two maintenance check-ins (30 min each).
- **Week 2:** Build delivery, client walkthrough, invoice. One selector fix from monitoring alert (15 min).
- **Week 3:** Light. Maybe a referral call. Documentation updates.
- **Week 4:** Quarterly review for 3 longest-running clients — check logs, verify data

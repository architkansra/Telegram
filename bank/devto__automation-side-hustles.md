# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been building automation tools for clients for six years. The first two years I traded time for money — custom scripts, Zapier setups, n8n workflows. It paid okay but capped hard. Then I flipped the model: build once, sell repeatedly. Three of those products now cover my mortgage.

Here's exactly how each one works, what it earns, and the trade-offs nobody talks about.

---

## Hustle 1: Shopify Order Routing Micro-SaaS

**What it does:** Routes orders to the nearest fulfillment center based on inventory levels, shipping zones, and carrier rates. Saves merchants 15–30% on shipping.

**Stack:** Node.js, PostgreSQL, hosted on Railway ($20/month). Shopify App Bridge for the admin UI. Webhooks handle real-time inventory sync.

**Revenue:** $2,400/month MRR from 18 stores. Churn is 3% monthly — mostly stores that close.

**How I got the first 5 customers:** Cold-emailed 200 Shopify Plus merchants using BuiltWith data. Offered a 30-day free trial with a setup call. 4 converted. The 5th came from a referral.

**The hard part:** Shopify's API rate limits. I hit the 2 requests/second limit during Black Friday traffic spikes. Had to implement a queue with BullMQ and Redis. Added $15/month for a Redis instance but saved the business.

**Honest limitation:** You're building on rented land. Shopify can change APIs, increase fees, or delist your app. I keep 6 months of runway in reserve specifically for platform risk.

---

## Hustle 2: Lead Enrichment API for Cold Email Agencies

**What it does:** Takes a domain or email, returns verified contact data — role, seniority, tech stack, funding history, LinkedIn URL. Agencies plug it into their Clay or Apollo workflows.

**Stack:** Python/FastAPI, PostgreSQL, hosted on Fly.io ($35/month). Data sources: Apollo API, Hunter.io, Clearbit (grandfathered plan), plus my own scrapers for tech stack detection.

**Revenue:** $4,100/month from 12 agency clients on usage-based pricing ($0.08/enrichment, $500 minimum).

**How I got the first 3 clients:** Posted a technical writeup on how I built the tech stack detector (Wappalyzer + custom heuristics) in a private Slack for agency owners. Two DM'd me. One introduced me to his mastermind group.

**The hard part:** Data freshness. B2B data decays at ~3% per month. I run a nightly re-verification job on the top 50k domains. Costs $180/month in API calls but keeps bounce rates under 4%.

**Honest limitation:** This is a commodity market. Apollo, Clay, and ZoomInfo all compete on price. My moat is speed (sub-200ms p99) and the tech stack detector — but that's one feature copy away from irrelevance.

---

## Hustle 3: Notion → Webflow CMS Sync Tool

**What it does:** Two-way sync between Notion databases and Webflow CMS collections. Content teams write in Notion; marketing publishes to Webflow. No manual copy-paste.

**Stack:** TypeScript, Next.js API routes, Vercel (hobby plan, free). Notion SDK + Webflow API. Uses Inngest for reliable background jobs.

**Revenue:** $1,800/month from 42 users on a $49/month plan. Low churn (1.5%) because switching costs are high — once content workflows are built around it, teams don't leave.

**How I got the first 10 users:** Built a free Chrome extension that did one-way Notion → Webflow pushes. Listed it on the Notion template gallery and Webflow marketplace. 300 installs in month one. Upsold 12 to the paid two-way version.

**The hard part:** Notion's API doesn't have webhooks. I poll every 60 seconds. That's 1,440 API calls/day per active workspace. At scale this gets expensive. I'm migrating to a webhook relay service ($0.50/million events) but it adds complexity.

**Honest limitation:** Notion and Webflow both lack official webhook support. The polling architecture is a time bomb. If either platform adds native webhooks, my architecture needs a rewrite. If they add native sync, the product dies.

---

## The Meta-Pattern Across All Three

| Factor | Hustle 1 | Hustle 2 | Hustle 3 |
|--------|----------|----------|----------|
| Platform risk | High (Shopify) | Medium (data providers) | High (Notion + Webflow) |
| Support load | Low (2 hrs/week) | Medium (5 hrs/week) | Low (1 hr/week) |
| Code complexity | Medium | High | Low |
| Time to $1k MRR | 4 months | 2 months | 6 weeks |
| My hourly rate (now) | $480 | $620 | $340 |

**What I'd do differently:** I built Hustle 1 and 3 as full apps with auth, billing, dashboards. Waste of time. Should have started as bare-metal APIs with Stripe payment links and a Notion page for docs. Hustle 2 started that way — fastest to revenue.

**The one tool I'd buy again:** Inngest for background jobs. Replaced my custom BullMQ + Redis setup across all three. Cut infrastructure costs 40% and eliminated "job stuck" support tickets.

---

## If You're Starting Now

Pick **one** platform with:
- API access (not just webhooks)
- Existing marketplace or discovery channel
- Merchants who pay for software (not hobbyists)

Build a **single workflow automation** that saves 5+ hours/week per user. Charge 10% of the time value. Ship in 3 weeks max.

Don't build a platform. Build a lever.

---

*Want the tech stack detector code from Hustle 2? It's in a private gist — DM me on Twitter @yourhandle and I'll share the link.*

# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I've been building automation tools for clients since 2019. Most of what I see sold as "passive income automation" is either snake oil or requires way more maintenance than advertised. Here's what actually worked for me, the numbers behind each, and where I still lose sleep.

## The Three That Stuck

### 1. Invoice Processing for Creative Agencies

**What it does:** Watches a shared Google Drive folder, extracts line items from PDF invoices using OCR, matches them against project codes in Airtable, and pushes clean data to QuickBooks via Zapier.

**Stack:** Google Apps Script + Tesseract.js (self-hosted on a $5 DigitalOcean droplet) + Airtable API + Zapier webhooks.

**Revenue:** $2,800/month from 14 agencies on a $200/month retainer each. Churn is near zero because switching costs are high—they'd have to retrain their whole accounts payable person.

**The catch:** OCR accuracy on handwritten receipts hovers around 78%. I built a manual review queue in Airtable that flags low-confidence extractions. My VA spends 3-4 hours/week clearing it. That's the hidden labor nobody mentions in the "passive" pitch.

### 2. Etsy Listing Generator for Print-on-Demand Sellers

**What it does:** Takes a CSV of design concepts (niche, style, color palette), hits Midjourney API for variations, runs them through a background removal service, generates SEO titles/tags using a fine-tuned GPT-3.5 model, and pushes draft listings to Etsy via their API.

**Stack:** Python on Railway ($20/month) + Midjourney API (unofficial, $30/month) + Remove.bg API + custom OpenAI fine-tune ($0.008/1K tokens) + Etsy API.

**Revenue:** $1,650/month from 11 sellers at $150/month. One seller at $500/month for unlimited designs.

**The catch:** Etsy's API rate limits are brutal—10 requests/second per app, but they count *draft creation* as 3 requests each. I queue everything with BullMQ and a Redis instance. Still hit 429 errors during holiday rushes. Had to build exponential backoff with jitter and a dead-letter queue for manual retry. Not "set and forget."

### 3. LinkedIn Lead Enrichment for B2B Consultants

**What it does:** Takes a CSV of LinkedIn profile URLs, scrapes public data (headline, company, location, recent posts), enriches with Apollo.io for verified emails, scores leads against an ICP rubric, and outputs a prioritized Airtable base with outreach templates.

**Stack:** Puppeteer on a dedicated VPS ($40/month for 4 cores/8GB RAM) + Apollo API ($49/month) + custom scoring algorithm in Node.js.

**Revenue:** $3,200/month from 8 consultants at $400/month. Highest ticket, lowest volume.

**The catch:** LinkedIn's anti-scraping gets smarter every quarter. I rotate residential proxies ($120/month for 50GB via Bright Data), randomize delays, mimic human scroll patterns, and still lose 2-3 accounts per month to permanent bans. Budget for account replacement is built into pricing. If LinkedIn rolls out hard CAPTCHA on profile views, this entire hustle dies overnight.

## The Pattern Nobody Talks About

Every automation side hustle that survives past six months has three things in common:

1. **Human-in-the-loop is a feature, not a bug.** The 20% of edge cases that break your automation? That's where your margin lives. Clients pay for the *reliability* of the 80%, but they *stay* for how you handle the 20%.

2. **Distribution > technology.** My invoice processor uses boring tech. The agency that referred 6 of my 14 clients? I met their ops director at a boring local Chamber of Commerce breakfast in 2021. Cold email conversion for this niche: 0.8%. Warm intro conversion: 34%.

3. **Platform risk is real and uninsurable.** Etsy API changes, LinkedIn lawsuit, QuickBooks deprecates an endpoint. I keep 3 months of operating expenses in reserve specifically for "platform broke my shit" scenarios. Has saved me twice.

## Numbers Summary

| Hustle | Monthly Revenue | Monthly Costs | Net | Hours/Week Maintenance |
|--------|----------------|---------------|-----|------------------------|
| Invoice Processing | $2,800 | $420 | $2,380 | 4-5 |
| Etsy Generator | $1,650 | $380 | $1,270 | 6-8 |
| LinkedIn Enrichment | $3,200 | $650 | $2,550 | 8-10 |
| **Total** | **$7,650** | **$1,450** | **$6,200** | **18-23** |

That's not passive. That's a part-time job with better margins and zero meetings.

## What I'd Do Differently

I built all three as custom solutions for the first client, then productized. That meant rewriting the invoice processor *twice* because the first version hardcoded too many agency-specific workflows. The Etsy tool still has a "custom prompt" field per client that creates technical debt every time someone wants a new tag format.

If I started over: build the *core engine* as a proper multi-tenant SaaS from day one, even if you only have one customer. The migration pain later costs 5x what the upfront architecture costs now.

## The Honest Limitation

**I cannot scale past ~$10K/month without hiring.**

The LinkedIn hustle especially—proxy management, account warming, ban appeals, client onboarding calls—hits a hard ceiling at 12-15 clients solo. I've tried subcontracting the VA work. Quality drops, clients notice, churn spikes. The automation *code* scales infinitely. The *business* around it doesn't.

That's the trade-off nobody sells you: automation side hustles cap out at "very nice salary" unless you accept becoming an agency owner. Which is a different job entirely.

---

*Currently running all three. The invoice processor is on year 3. Etsy tool survived the 2023 API migration. LinkedIn tool is one policy change

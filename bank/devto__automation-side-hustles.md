# Automation side hustles

# Building Automation Side Hustles That Actually Pay the Bills

I've been running automation side projects for six years. Three of them still deposit money into my account every month without me touching them. Two died because I built them on platforms that changed their APIs. One made $400/month for eighteen months before the client ghosted me.

Here's what I've learned about building automation income streams that survive.

## The Three Models That Work

### 1. Done-for-You Report Automation

A local marketing agency pays me $350/month to automate their client reporting. They used to spend six hours every Monday copying data from Google Analytics, Search Console, Facebook Ads, and their CRM into slide decks.

**What I built:** A Python script that pulls from all four APIs, normalizes the data, and populates a Google Slides template via the Slides API. Runs every Monday at 6 AM on a $5 DigitalOcean droplet.

**Stack:** Python 3.11, `google-analytics-data`, `google-ads`, `facebook-business`, `python-pptx`, `gspread` for the CRM export. Cron job triggers it. Logs to a private Discord webhook so I know when something breaks.

**Time to build:** Three weekends. **Maintenance:** About 45 minutes per quarter when an API version changes.

### 2. E-commerce Order Enrichment

A Shopify store owner sells personalized pet products. They needed order data enriched with customer lifetime value, predicted next-purchase date, and product affinity scores — then pushed to Klaviyo for segmentation.

**What I built:** A webhook receiver (FastAPI on Railway, $20/month) that catches `orders/create`, queries their Postgres replica for historical data, runs a scikit-learn model I retrain monthly, and patches the customer profile in Klaviyo via their REST API.

**Stack:** FastAPI, Railway, `scikit-learn`, `pandas`, `psycopg2`, Klaviyo API v2023-07-15. The model is a simple gradient boosting regressor — nothing fancy, but it beats their "VIP if >$200 spent" rule by 34% on repeat purchase prediction.

**Revenue:** $600/month retainer plus $50 per model retrain (quarterly). **Maintenance:** Two hours per quarter for retrain + validation.

### 3. Lead Qualification Pipeline

A B2B SaaS founder came to me with 2,000 cold leads in a CSV and no time to qualify them. Built a pipeline that enriches each lead with Clearbit data, scores them against their ICP using a weighted formula, and pushes qualified leads to their CRM with a personalized outreach sequence.

**What I built:** Google Apps Script (free) that reads from a Sheet, calls Clearbit's enrichment API ($99/month for 2,500 calls), applies scoring logic, writes results back, and triggers a Zapier webhook ($29/month) to create deals in Pipedrive with pre-written email templates.

**Revenue:** One-time $2,500 build fee + $150/month for ongoing enrichment of new leads. **Maintenance:** Near zero — Clearbit's API has been stable for years.

## The Stack I Actually Use

| Layer | Tool | Monthly Cost |
|-------|------|--------------|
| Compute | DigitalOcean droplets / Railway / Cloud Run | $5–$40 |
| Scheduling | Cron / GitHub Actions / Cloud Scheduler | Free |
| Monitoring | Healthchecks.io + Discord webhooks | Free |
| Secrets | Doppler (free tier) / 1Password CLI | Free–$3 |
| Database | Postgres on Railway / Supabase | $0–$20 |
| Version control | GitHub private repos | Free |

I avoid: AWS Lambda (cold starts + debugging pain), Zapier for anything mission-critical (debugging is a nightmare), no-code tools for logic-heavy flows (you hit walls fast).

## How I Find Clients

Cold email doesn't work for this. Three channels that do:

1. **Upwork** — Filter for "automation," "API integration," "data pipeline." Bid $2,500–$5,000 fixed price. My win rate: ~12%. Takes 3–4 proposals per win.
2. **Indie Hackers / Twitter** — Post a case study once per quarter. "Automated X for Y, saved Z hours, now pays $W/month." DMs follow.
3. **Referrals from agencies** — I have relationships with three marketing agencies. They white-label my automations to their clients at 2.5x my rate. I'm fine with that — zero sales effort on my end.

## The Honest Limitation

**Platform risk is real and you cannot fully eliminate it.**

The $400/month client I mentioned? They used a Chrome extension I built to scrape their supplier's portal for inventory updates. The supplier redesigned their frontend, broke my selectors, and the client refused to pay for a rewrite. I lost eighteen months of recurring revenue in one week.

Now I only build on:
- Official documented APIs with versioning
- Webhooks I control
- Data sources the client owns (their database, their Shopify store, their Google Workspace)

If a prospect wants me to scrape a third-party site without an API, I decline. No exceptions. That rule has cost me maybe $15k in potential revenue over three years, but it's why the three remaining projects are still running.

## Pricing Framework

| Project Type | Pricing Model | Typical Range |
|--------------|---------------|---------------|
| One-time build + handoff | Fixed fee | $2,000–$8,000 |
| Ongoing maintenance | Monthly retainer | $150–$600 |
| White-label for agencies | Revenue share | 30–40% of their client fee |
| Usage-based (per 1k runs) | Per-unit | $10–$50 |

I never charge hourly. It misaligns incentives — I want to build efficient systems, not bill more hours.

## One Concrete Starting Point

If you have zero clients right now:

1. Pick one platform you know well (Shopify, HubSpot, Airtable, Notion, Google Workspace)
2. Build a genuine useful automation for yourself or a friend — something that saves 2+ hours/week
3. Document it: problem, solution, stack, time saved, screenshots of the working system
4. Post that case study on Indie Hackers and LinkedIn
5. DM three agencies that serve that platform's ecosystem: "I built this. Happy to white-label it for your clients."

That's how my first paid project happened. Took six weeks from "I know

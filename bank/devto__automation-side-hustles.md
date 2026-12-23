# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automation income streams. I started with a single Python script that saved me four hours of manual data entry every week at my day job. That script became the template for everything that followed.

## The First Hustle: E-commerce Product Data Enrichment

A friend runs a mid-sized Shopify store selling kitchen gadgets. Their supplier sends a CSV with 2,000 SKUs every month — bare bones: title, SKU, cost. No descriptions, no SEO keywords, no images. My friend was paying a VA $18/hour to manually enrich each listing. At 15 minutes per product, that's 500 hours a month.

I wrote a Python pipeline that:
- Pulls the supplier CSV via SFTP (paramiko)
- Queries Google Custom Search API for competitor product pages matching each SKU
- Extracts descriptions, specs, and images using BeautifulSoup + regex patterns I tuned over three months
- Generates SEO-optimized titles and meta descriptions using a fine-tuned GPT-3.5 model (cost: ~$12/month in API calls)
- Pushes enriched data back to Shopify via their Admin API

The pipeline runs on a $5/month DigitalOcean droplet triggered by a cron job. First month processed 2,000 SKUs in 47 minutes. My friend now pays me $800/month — less than half the VA cost — and I spend maybe 30 minutes a month monitoring logs and handling edge cases.

**Tool stack:** Python 3.11, requests, beautifulsoup4, openai, shopify-api-python, cron, loguru for structured logging.

## The Second Hustle: Real Estate Lead Scoring for a Local Brokerage

A brokerage owner I met at a meetup was drowning in Zillow/Realtor.com leads. Their agents were calling every lead equally — 200+ per week — with a 3% conversion rate. They needed prioritization.

I built a scoring model using:
- Public record data from the county assessor API (property value, ownership history, tax delinquency)
- Lead behavior signals from their CRM webhook (email opens, link clicks, property views, time on site)
- Demographic enrichment via Clearbit's free tier (company, role, estimated income bracket)

The model is a simple XGBoost classifier trained on 18 months of their historical conversion data (1,847 closed deals, 42,000 leads). Features: 23 total. AUC: 0.87 on holdout test set.

Deployment: FastAPI endpoint on Railway ($5/month), called via CRM webhook on new lead creation. Returns a score 0-100 and top three reasoning factors. Agents now call only leads scoring 70+. Conversion jumped to 11% on that tier. Brokerage pays $1,200/month.

**Honest limitation:** The model drifts. Every quarter I retrain on fresh data. Last quarter the AUC dropped to 0.82 because market conditions shifted — interest rates changed buyer behavior patterns. Retraining took four hours. If I stop maintaining it, the value evaporates in 6-8 months.

## The Third Hustle: Automated Newsletter Curation for Niche B2B Newsletters

Three newsletter operators in the industrial maintenance space each pay $300/month. They need 5-7 relevant links per issue, twice weekly. They were manually scanning 40+ trade publications, RSS feeds, and Twitter lists.

My system:
- 87 RSS feeds + 12 Twitter lists (via Twitter API v2, $100/month for elevated access) + 3 Reddit subreddits
- Article extraction with newspaper3k, filtered by keyword taxonomy (200+ terms I built with each client)
- Deduplication via MinHash LSH (datasketch library) — catches near-duplicates across sources
- Relevance scoring with sentence-transformers (all-MiniLM-L6-v2) against each client's "ideal article" embeddings
- Top 15 candidates delivered to a private Notion database via API, tagged by client
- Client picks final 5-7, adds commentary, publishes

Runs on a Hetzner CX22 (€4.51/month) with systemd timers. Total API costs: ~$140/month across all three clients. My net: $760/month for ~2 hours of monthly oversight.

## The Meta Lesson: It's Not the Code, It's the Contract

All three hustles share one structure: **I own the infrastructure, they own the domain expertise.**

- I don't know kitchen gadgets. My friend knows which specs buyers care about.
- I don't know real estate. The brokerage knows which lead signals actually predict closes.
- I don't know industrial maintenance. The newsletter editors know what their readers click.

My job: build the pipe, keep it flowing, fix it when it clogs. Their job: define "clean water," pay for the pipe.

## What I'd Do Differently

I undercharged the first client for six months because I impostor-syndrome'd the pricing. The script saved them $9,000/month in VA costs. I charged $800. Should have started at $2,500 and negotiated down.

Also: I didn't document the first two systems well. When the Shopify API deprecated the endpoint I used, I spent a Sunday debugging instead of having a runbook. Now every system has a `/docs` folder with: architecture diagram (Mermaid), API credentials inventory, failure modes and runbooks, retraining/retuning procedures.

## The Numbers Summary

| Hustle | Monthly Revenue | Monthly Cost | My Time/Month | Client Since |
|--------|----------------|--------------|---------------|--------------|
| E-commerce enrichment | $800 | $17 | 30 min | 14 months |
| Real estate scoring | $1,200 | $5 | 4 hours (quarterly retrain) | 9 months |
| Newsletter curation | $900 | $140 | 2 hours | 6 months |
| **Total** | **$2,900** | **$162** | **~7 hours** | |

Net: ~$2,738/month for roughly one work day. Covers my mortgage with $300 left over.

## The Catch

This isn't passive. The brokerage model drifted. The Shopify API changed. Twitter's API pricing shifted twice. One client paused for three months during budget

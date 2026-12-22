# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I started my first automation side hustle in a cramped apartment with a $200 laptop and zero clients. Three years later, the combined revenue covers my mortgage. Here's exactly what I built, the tools I use, and the trade-off nobody talks about.

## The Three Hustles

### 1. Lead Enrichment for Cold Email Agencies
**Monthly revenue:** $2,800–$3,400  
**Time investment:** 4–6 hours/week maintenance  

Agencies pay me to take their raw lead lists (company names, domains) and return enriched data: verified emails, tech stack, funding history, hiring signals. I charge $0.15 per enriched lead with a 1,000-lead minimum.

**Stack:**
- Apollo API for base contact data
- Hunter.io for email verification
- BuiltWith API for tech stack
- Crunchbase API for funding data
- n8n workflows orchestrating the pipeline
- Google Sheets as the delivery format (clients love sheets)

**The workflow:** Client drops a CSV in a shared Drive folder → n8n picks it up → enriches through each API → deduplicates → validates emails → outputs clean CSV back to Drive → emails client. Total runtime: 12 minutes per 1,000 leads.

**Hard lesson:** Apollo rate limits killed my first version. I now run a queue with exponential backoff and a 200-requests-per-minute ceiling. Costs me $47/month in API fees across all three hustles combined.

### 2. Competitor Price Monitoring for E-commerce Brands
**Monthly revenue:** $1,900–$2,200  
**Time investment:** 2–3 hours/week  

Five Shopify stores pay me to track 50–200 competitor SKUs each. I deliver a daily CSV with price changes, stock status, and "buy box" shifts on Amazon listings.

**Stack:**
- Playwright (headless Chrome) for JavaScript-heavy sites
- Oxylabs residential proxies ($300/month for 40GB — shared across all projects)
- PostgreSQL for historical pricing
- Metabase dashboards clients can self-serve
- Cron jobs on a $24/month Hetzner VPS

**The workflow:** Sitemap discovery → product URL extraction → scheduled scrapes at 2 AM and 2 PM local time → diff against yesterday's data → flag changes >5% or stock flips → email summary + full CSV.

**Hard lesson:** Playwright eats memory. I run 4 browser contexts max, recycle every 50 pages, and restart the whole process every 6 hours via systemd. Learned this after OOM kills lost three days of data.

### 3. Content Repurposing for Course Creators
**Monthly revenue:** $1,200–$1,600  
**Time investment:** 3–4 hours/week (mostly review)  

Three creators send me long-form videos. I output: 8–12 TikTok/Reels clips, 3–5 YouTube Shorts, a blog post, a newsletter section, and 15 tweet threads. They review once, I post to their Buffer queues.

**Stack:**
- Whisper.cpp (local, free) for transcription
- GPT-4o via OpenAI API for clip selection and copywriting ($80–$120/month)
- FFmpeg for video slicing
- Buffer API for scheduling
- Notion for the review workflow

**The workflow:** Drop video in Drive → Whisper transcribes locally → GPT identifies viral moments with timestamps → FFmpeg cuts clips → GPT writes platform-specific captions → Notion task created for creator approval → Buffer schedules on approval.

**Hard lesson:** Whisper.cpp on CPU takes 3x real-time. A 90-minute video = 4.5 hours transcription. I run it overnight on the same Hetzner box. GPU would be faster but the VPS doesn't have one. Trade-off accepted.

## The Numbers That Matter

| Hustle | Monthly Rev | API/Infra Cost | Net | Hours/Wk |
|--------|-------------|----------------|-----|----------|
| Lead Enrichment | $3,100 avg | $180 | $2,920 | 5 |
| Price Monitoring | $2,050 avg | $340 | $1,710 | 2.5 |
| Content Repurposing | $1,400 avg | $200 | $1,200 | 3.5 |
| **Total** | **$6,550** | **$720** | **$5,830** | **11** |

All three run on one Hetzner CX42 (8 vCPU, 16GB RAM, 160GB NVMe) at €32/month. The proxies are the biggest line item.

## How I Got the First Client for Each

**Lead enrichment:** Posted a case study on LinkedIn showing how I enriched 500 leads for a friend's agency in 18 minutes. Tagged the agency owner. His competitor DM'd me same day.

**Price monitoring:** Cold-emailed 40 Shopify stores using a template that referenced their specific competitor set. Three replied. One converted. Template: "I noticed you compete with [Brand X] and [Brand Y] on [Product Category]. I built a tool that tracks their pricing daily. Want a free week of data?"

**Content repurposing:** Reached out to creators whose long-form videos I genuinely watched. Sent them 3 free clips from their latest video with captions ready. Two said yes immediately.

## The Honest Limitation

**Client concentration risk.** My top client across all three hustles represents 38% of revenue. If they churn, I lose $2,200/month overnight. I've been trying to diversify for 14 months — every new client reduces the percentage, but the absolute dollar amount from the big client keeps growing because they keep expanding scope.

I don't have a solution yet. The work is too sticky to fire them, and too specialized to replace quickly. This is the reality nobody posts about: automation side hustles are service businesses wearing software clothes. The code scales. The relationships don't.

## What I'd Do Differently

1. **Standardize the stack sooner.** First hustle used Zapier, second used n8n, third used custom Python. Migrating hustle 1 to n8n last quarter saved me 3 hours/week debugging.

2. **Build the admin panel first.** Every hustle needed: client auth, usage tracking,

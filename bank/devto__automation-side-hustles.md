# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automated income streams. I just got tired of doing the same manual tasks for clients and started scripting my way out of them. Three years later, those scripts pay my mortgage.

Here's exactly what they are, how they work, and what it actually takes to maintain them.

## The Three Hustles

### 1. E-commerce Product Data Enrichment ($2,100/mo)

**What it does:** Pulls raw product feeds from 12 Shopify and WooCommerce stores, enriches them with SEO-optimized descriptions, structured data markup, and alt text, then pushes updates back via API.

**The stack:** Python (requests, beautifulsoup4, openai), PostgreSQL on a $5 DigitalOcean droplet, GitHub Actions for scheduling.

**How I got the first client:** I was doing this manually for a friend's store—copying manufacturer specs, rewriting descriptions, adding schema. Took 4 hours per 100 SKUs. I wrote a script to do it in 12 minutes. She paid me $800 to set it up and $300/mo to run it. Three referrals later, I had 12 stores.

**Current maintenance:** 2-3 hours/month. Mostly handling API version changes (Shopify updates their GraphQL schema quarterly) and occasional prompt tuning when OpenAI changes model behavior.

**The hard part:** Product data is messy. One client's feed has HTML in the description field. Another puts variant info in a JSON blob inside a CSV column. I spend 80% of dev time on edge cases, 20% on the actual enrichment logic.

### 2. Lead Gen Form Scraping & Qualification ($1,400/mo)

**What it does:** Monitors 40+ directory sites (Clutch, GoodFirms, DesignRush, niche industry directories) for new agency listings, extracts contact info, scores leads against my clients' ICP criteria, delivers qualified prospects to a Google Sheet with enrichment data (company size, tech stack, funding history).

**The stack:** Playwright for rendering (too many sites block requests), Redis for deduplication, Clearbit + Apollo APIs for enrichment, n8n for the workflow orchestration.

**Revenue model:** Three agency clients at $400/mo each, plus one at $200/mo for a lighter tier. They get 15-30 qualified leads per month. My cost per lead is about $0.40 in API credits.

**The limitation I didn't expect:** Directory sites change their DOM structure constantly. I lose 2-3 sources per quarter. I've built a monitoring alert that catches when extraction fails, but I still spend a Saturday morning every few months rewriting selectors. Playwright's auto-waiting helps, but it's not magic.

### 3. Content Repurposing Pipeline ($900/mo)

**What it does:** Takes long-form content (blog posts, podcast transcripts, webinar recordings) and produces: 8-12 tweet threads, 3-5 LinkedIn posts, 1 newsletter issue, 5-8 short-form video scripts with timestamps.

**The stack:** Whisper.cpp for local transcription (free, runs on my M1 Mac Mini), LangChain for chunking and prompt chaining, a custom prompt library I've refined over 200+ pieces of content.

**Clients:** Two B2B SaaS founders and one VC. They drop a Notion page URL in a shared database; 45 minutes later the assets appear in a review folder.

**The honest trade-off:** Quality varies by source material. A well-structured 3,000-word blog post yields great output. A rambling 90-minute podcast with three hosts talking over each other? The thread hooks are weak, the timestamps are off. I charge less for audio sources and set expectations upfront. Some clients still complain. I've learned to say no to raw Zoom recordings without chapters.

## The Infrastructure That Makes It Sustainable

**Shared foundation:** All three run on the same $20/mo DigitalOcean droplet (2 vCPU, 4GB RAM, 80GB SSD). PostgreSQL handles job queues, logging, and client config. A single n8n instance orchestrates everything—webhooks, schedules, retries, notifications.

**Observability:** Every run logs to a `jobs` table with status, duration, error message, input/output hashes. I have a simple admin dashboard (React, 400 lines) that shows success rates per client per week. If a client's success rate drops below 95%, I get a Slack alert.

**Deployment:** `git push origin main` → GitHub Actions runs tests → deploys via SSH → restarts systemd services. Zero-downtime for the API endpoints; scheduled jobs just pick up new code on next run.

**Secrets management:** `.env` file on the server (not in repo), synced via 1Password CLI during deploy. Rotated quarterly.

## What Nobody Tells You About Automation Income

**It's not passive.** The "build once, run forever" narrative is a lie. APIs change. Sites break. Models drift. Clients ask for "one small tweak" that becomes a week of work. I spend 15-20 hours/month maintaining these three streams. That's a part-time job.

**Client concentration risk is real.** My top client is 35% of revenue. If they churn, I feel it. I'm actively trying to diversify but it's slow—each new client requires onboarding their specific data quirks.

**The money isn't in the code.** It's in the domain knowledge. I know exactly which Shopify metafields break during enrichment. I know which directory sites require login walls. I know that Whisper.cpp's `tiny.en` model is 10x faster than `base.en` and "good enough" for podcast audio. That knowledge compounds. The code is replaceable; the accumulated edge-case handling isn't.

**Pricing is hard.** I started too low ($150/mo for the enrichment). Raised prices 40% last year. One client pushed back, I showed them the manual cost comparison (their VA at $25/hr × 16 hrs/mo = $400), they stayed. The other two didn't blink. I should have charged more from the start.

## How to Start (If You Actually Want To)

Don't build a platform. Build one solution for one person you know.

1. **Find a manual process** someone pays for repeatedly. Not "I think people need this"—an actual person handing you actual money.
2. **Do it manually 3-5 times.** Document every step. Time yourself. Note every edge case.
3. **Automate the stable 80%.** Leave the

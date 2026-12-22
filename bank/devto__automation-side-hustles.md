# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent

I didn't set out to build a portfolio of automation income streams. I just got tired of doing the same manual tasks for clients and started scripting my way out of them. Three years later, those scripts pay my rent in a mid-sized Midwestern city.

Here's the breakdown of each one, what it actually takes to maintain, and the trade-off nobody talks about.

## 1. E-commerce Order Routing for a Niche Supplement Brand

**What it does:** Pulls orders from Shopify, checks inventory across three warehouses, assigns each line item to the optimal fulfillment location based on stock levels and shipping zones, then pushes tracking back to Shopify and emails the customer.

**Stack:** Python, Shopify Admin API, ShipStation API, PostgreSQL on a $5 DigitalOcean droplet, cron every 15 minutes.

**Revenue:** $1,400/month retainer from the brand owner. They'd pay more but I capped it—this runs on 200 lines of code and I don't want to own their entire ops stack.

**Maintenance:** ~2 hours/month. Mostly API version bumps and the occasional warehouse adding a new SKU format.

**The hard part:** The brand owner changes 3PLs every 18 months. Each migration means rewriting the warehouse abstraction layer. I charge a separate $2,500 migration fee now because the last one took a weekend.

## 2. Lead Enrichment Pipeline for a B2B Agency

**What it does:** Takes raw form submissions from their Webflow site, enriches each lead with Clearbit + Apollo data, scores them against their ICP criteria, routes high-score leads to Slack with a formatted card, dumps the rest into a weekly CSV for their SDR team.

**Stack:** n8n (self-hosted on Railway, $20/month), Clearbit API, Apollo API, Webflow webhooks, Slack webhook.

**Revenue:** $800/month + $150 per 1,000 leads over 5,000/month. They're at ~7,200 leads/month currently.

**Maintenance:** ~1 hour/month. n8n updates occasionally break a node. Clearbit's enrichment schema changed once and I had to remap 12 fields.

**The hard part:** The agency's ICP definition changes quarterly. I built a Google Sheet they edit as the "source of truth" for scoring rules—company size, tech stack, role keywords. The n8n workflow reads that sheet on every run. They break it about once a quarter by deleting a column. I added validation but sheets are sheets.

## 3. Content Repurposing Engine for a Course Creator

**What it does:** Watches a Google Drive folder for new video uploads. Transcribes via Whisper (local, GPU instance), chunks the transcript by topic using an LLM, generates: 3 LinkedIn posts, 5 tweets, 1 newsletter section, 2 YouTube Shorts scripts, and a blog post outline. Drops everything into a Notion database with status tags.

**Stack:** Python, faster-whisper on a RunPod A100 (spin up/down per job, ~$0.30/video), GPT-4o for chunking/generation, Google Drive API, Notion API. Triggered by a Cloud Run job polling Drive every hour.

**Revenue:** $2,200/month. They produce 8-12 videos/month. I charge per video after 10.

**Maintenance:** ~3 hours/month. Prompt tuning is the real work. The creator's voice shifts, their audience reacts differently to certain formats, and I'm constantly adjusting the few-shot examples in the prompts.

**The hard part:** Whisper hallucinates proper names. The creator has a unique framework name ("The AMPLIFY Method") that Whisper hears as "the amplify method" or "the amp method." I built a post-processing regex pass with a custom dictionary, but new terms appear every course launch.

---

## The Trade-off Nobody Mentions

**You become the single point of failure for someone else's business process.**

All three clients have my phone number. When the Shopify webhook fails at 2 AM because Shopify changed their rate limit headers, I'm the one who fixes it. When n8n eats a webhook payload and the agency misses a hot lead, they text me. When the course creator launches a $50K cohort and the Drive watcher misses the first video, I'm debugging RunPod cold starts at midnight.

I've automated the *work* but not the *responsibility*.

**Mitigations I've built:**
- Every pipeline has a dead-letter queue (a simple Postgres table) and a daily digest email showing failures
- I document runbooks in Notion for each client—API keys, server IPs, how to manually re-run a job
- I'm slowly moving the two Python pipelines to Temporal so retries and visibility are built in, but that's a 40-hour migration per pipeline

**What I'd do differently:** Charge a higher retainer that includes an SLA, or build a second developer into the bus factor from day one. Currently I'm the bus factor.

---

## Numbers Summary

| Hustle | Monthly Revenue | Monthly Hours | Infra Cost | Stack Complexity |
|--------|----------------|---------------|------------|------------------|
| Order routing | $1,400 | 2 | $5 | Low |
| Lead enrichment | $1,100* | 1 | $20 | Medium |
| Content engine | $2,200 | 3 | ~$40 | High |
| **Total** | **$4,700** | **6** | **~$65** | — |

*Includes overage fees at current volume.

---

## How to Start Without Quitting Your Job

1. **Pick one manual process you already do at work.** Not a hypothetical. Something you've done 20+ times.
2. **Script the happy path only.** Hardcode the inputs. Get it running locally.
3. **Add one observability hook.** Log to a file, send a Slack message, write a row to a sheet. Just know when it ran and if it succeeded.
4. **Find someone who hates that process.** Offer to run it for them free for a month. Get feedback. Then charge.
5. **Don't generalize.** Build for their exact workflow. Generalization is where maintenance explodes.

---

## Tools I Actually Use Daily

- **n8n** (self-hosted) — visual workflows for anything with webhooks/APIs. Beats Zapier on cost and control once you pass ~10k executions/month.
- **RunPod**

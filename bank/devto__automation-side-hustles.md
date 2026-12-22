# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

## The Stack That Actually Works

After two years of trial and error, here's what stuck: **Python + n8n + PostgreSQL + DigitalOcean droplets**. That's the entire infrastructure. Costs me $24/month total for three separate income streams.

I started with Zapier. Spent $400 in three months before realizing every workflow I built could run on n8n self-hosted for the cost of a $6 droplet. The migration took a weekend. Now I have zero per-task fees and full control over retry logic, webhooks, and custom nodes.

## Hustle 1: E-commerce Price Monitoring ($1,200–1,800/month)

**The problem:** Small Shopify stores lose money when suppliers change prices. They don't have time to check 50+ SKUs weekly.

**My solution:** A n8n workflow that runs every Tuesday at 6 AM:
1. Pulls product catalogs via Shopify Admin API (REST, not GraphQL—simpler pagination)
2. Hits supplier APIs or scrapes price pages with Cheerio
3. Compares against stored baselines in Postgres
4. Sends Slack alerts only when variance exceeds 3%
5. Auto-generates CSV for the store owner to bulk-upload

**Numbers:** 12 stores × $120/month = $1,440 MRR. Churn is near zero because the ROI is obvious—one caught price hike saves them more than the annual fee.

**The catch:** Supplier APIs break silently. I spend ~2 hours/month fixing selectors or handling new auth flows. Built a "health check" workflow that pings each supplier endpoint daily and alerts me when something returns 5xx or unexpected JSON structure. Reduced firefighting by 80%.

## Hustle 2: Lead Enrichment for Agencies ($800–1,100/month)

**The problem:** Marketing agencies get CSV lists of 5,000 prospects with just name + company. They need email, LinkedIn, tech stack, funding data—yesterday.

**My solution:** Python script orchestrated by n8n, triggered by Google Drive webhook:
1. Agency drops CSV in shared folder
2. n8n detects new file, spins up enrichment job
3. Python worker hits: Apollo.io (email), LinkedIn Sales Navigator (profile), BuiltWith (tech stack), Crunchbase (funding)
4. Merges results, deduplicates, outputs enriched CSV back to Drive
5. Sends completion email with summary stats

**Pricing:** $0.18/record, minimum $200/job. Agencies love it because they bill clients $0.50+/record. My margin is ~70% after API costs.

**The catch:** Apollo rate limits are brutal. I rotate across 3 API keys and implement exponential backoff with jitter. Still hit 429s during peak weeks. The honest trade-off: I could pay for higher tiers, but that eats margin. Accepting 4-hour turnaround instead of 30-minute keeps this profitable.

## Hustle 3: Content Repurposing Pipeline ($400–600/month)

**The problem:** Podcasters and YouTubers know they should post clips to TikTok/Reels/Shorts, but editing takes 3 hours per episode.

**My solution:** n8n + ffmpeg + Whisper + GPT-4o-mini:
1. Webhook receives new video URL (Dropbox, Drive, S3)
2. ffmpeg extracts audio → Whisper (local, faster-whisper model) generates transcript with timestamps
3. GPT-4o-mini identifies 3–5 "viral moments" with start/end times
4. ffmpeg cuts vertical clips (9:16), adds burned-in captions from transcript segments
5. Uploads to client's Buffer/Hootsuite via API

**Pricing:** $35/episode, 12-episode minimum. 4 recurring clients.

**The catch:** Whisper hallucinates proper names. I built a correction dictionary per client (host names, product terms, sponsor names) that runs as a post-processing step. Adds 15 minutes setup per new client but eliminates 90% of caption errors.

## The Infrastructure Reality

**Monitoring:** Uptime Kuma on a separate $4 droplet watches all webhooks, APIs, and database connections. Alerts to my personal Telegram. Zero cost, saves me from "client texts me at 11 PM because workflow stopped" scenarios.

**Backups:** pg_dump to Backblaze B2 nightly. $0.50/month. Tested restore once—took 12 minutes.

**Secrets:** Bitwarden CLI injects API keys at runtime. Nothing in repo, nothing in n8n UI. Rotated quarterly.

**The real limitation:** I'm the single point of failure. If I get sick, three income streams pause. Documented runbooks exist for each hustle (Notion, 15 pages total), but no one else knows the supplier quirks or client preferences. Hiring a part-time dev would cost $1,500+/month and introduce communication overhead. For now, I accept the key-person risk.

## What I'd Tell My Past Self

1. **Start with n8n self-hosted.** Zapier/Make pricing scales against you. The learning curve is real—spend a weekend on the official workshop tutorials.
2. **Charge per outcome, not per hour.** Agencies don't care how long enrichment takes. They care about cost per qualified lead.
3. **Build the health check first.** Every integration needs a "is this still working?" workflow before the actual workflow.
4. **Use boring tech.** PostgreSQL, Python, cron-style triggers. The exciting stack creates exciting problems at 2 AM.
5. **Say no to custom one-offs.** Three standardized products beat ten bespoke scripts every time.

---

*Currently running these on autopilot while building a fourth: automated SEO content briefs for niche site operators. Same stack, different prompt engineering. Will update when it hits $500 MRR.*

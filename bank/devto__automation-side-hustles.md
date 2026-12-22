# Automation side hustles

# How I Built Three Automation Side Hustles That Actually Pay the Bills

I started my first automation side hustle in 2019 with a Python script that scraped job boards and emailed me matches. It made $0. The second one—a Discord bot that posted crypto price alerts—made $47 before the API changed. The third one, a workflow automation service for local agencies, now pays my mortgage.

Here's what actually worked, what didn't, and the specific tools I use.

## The One That Failed: Passive Income Myths

My first mistake was building for "passive income." I spent six weeks on a Chrome extension that auto-filled job applications. Total revenue: $12. The problem wasn't the code—it was distribution. I had no audience, no SEO, no sales process. I built a product nobody knew existed.

**Lesson:** Automation side hustles aren't passive. They're service businesses with code as leverage.

## Hustle #1: Lead Gen Automation for Local Services ($2,800/mo)

A roofing contractor friend complained about missing calls while on roofs. I built a Twilio + Airtable system that:
- Answers calls after 3 rings
- Transcribes voicemails via AssemblyAI
- Pushes structured leads to their CRM
- Sends SMS confirmation to the homeowner

**Stack:** Twilio ($15/mo), AssemblyAI ($0.00025/sec), Airtable Pro ($24/mo), n8n self-hosted on a $5 DigitalOcean droplet.

**Pricing:** $297 setup + $197/mo maintenance. Three clients = $891/mo recurring. I spend ~2 hours/month on support.

**The catch:** You're on call when Twilio goes down. Last quarter I lost a client because their SIP trunk failed at 2 AM and I didn't wake up. Now I pay a friend $100/mo for escalation coverage.

## Hustle #2: Content Repurposing Pipeline ($1,400/mo)

A marketing agency needed to turn one podcast episode into 12 pieces of content. I built an n8n workflow that:
1. Downloads MP3 from RSS
2. Whisper transcribes (local GPU, $0 marginal cost)
3. GPT-4o splits into chapters, pulls quotes, writes LinkedIn posts, Twitter threads, blog outlines
4. Pushes to Notion database for their VA to review
5. Auto-schedules via Buffer API

**Stack:** n8n, local Whisper (RTX 3090), OpenAI API (~$0.12/episode), Buffer ($6/mo), Notion ($10/mo).

**Pricing:** $497/mo per show. Two shows = $994/mo. Margin is 94% because compute is local.

**The catch:** Whisper hallucinates proper names. Every episode needs 15 minutes of human cleanup. I tried fine-tuning—didn't help. The VA handles it now, but that's $200/mo of my margin.

## Hustle #3: E-commerce Order Enrichment ($3,200/mo)

A Shopify store owner manually copied orders into their ERP, then emailed tracking to customers. I built a Middleware layer:
- Shopify webhook → n8n → transforms data → pushes to NetSuite via SuiteTalk
- NetSuite fulfillment webhook → n8n → updates Shopify → triggers Klaviyo email

**Stack:** n8n cloud ($120/mo), NetSuite developer license (free), Klaviyo (client pays).

**Pricing:** $1,200 setup + $350/mo monitoring. One client, but they refer peers. Pipeline has 3 prospects at $2,800 each.

**The catch:** NetSuite's API is brittle. Schema changes break the sync quarterly. I charge for fixes, but it's unpredictable revenue. I'm building a schema-diff alert system to productize this.

## The Meta-Lesson: Sell Outcomes, Not Automation

Clients don't want "automation." They want:
- Missed calls → booked jobs
- 1 podcast → 12 assets without hiring
- Manual data entry → zero errors, 10 hours saved weekly

I price at 10-20% of the value created. The roofing client closes ~$15k/mo from my leads. $197/mo is a no-brainer.

## Tools I Actually Use Daily

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| n8n (self-hosted) | $5 (VPS) | Workflow engine |
| Twilio | $15-50 | Voice/SMS |
| AssemblyAI | $20-80 | Transcription |
| OpenAI API | $30-100 | LLM calls |
| DigitalOcean | $5-20 | Hosting |
| UptimeRobot | $0 | Monitoring |

Total infrastructure: ~$150/mo across all three hustles.

## One Honest Trade-off

**You become the bottleneck.** Every client adds surface area for failures. I capped at 5 retainer clients and now only take fixed-scope projects. The recurring revenue is nice, but the pager duty isn't. If I want to scale past $10k/mo, I need to hire or productize—and both require different skills than building workflows.

## Getting Your First Client

1. Pick one vertical (roofers, agencies, Shopify stores)
2. Interview 5 owners about their manual processes
3. Build a prototype for one—free, but with a testimonial agreement
4. Charge the next one 50% of your target rate
5. Raise prices with each case study

My first paying client came from a cold email to a Shopify store owner I found via BuiltWith. Subject line: "You're manually copying orders to NetSuite—I can fix that." 34% reply rate.

---

**Want the n8n templates?** I've open-sourced sanitized versions at [github.com/yourhandle/automation-templates](https://github.com/yourhandle/automation-templates). MIT license. Pull requests welcome—especially for the NetSuite schema watcher.

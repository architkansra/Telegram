# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Mortgage

I didn't set out to build a portfolio of automated income streams. I just got tired of doing the same repetitive tasks for clients who kept asking for the same things over and over.

Three years in, these three systems generate roughly $3,400/month combined. They're not passive in the "money while you sleep" fantasy sense — they require maintenance, monitoring, and occasional rebuilds. But they run without me touching them daily.

Here's exactly how each one works, what it costs to run, and where they break.

---

## Hustle 1: E-commerce Product Description Generator

**Monthly revenue:** ~$1,800  
**Time to build:** 6 weeks  
**Ongoing maintenance:** 2-3 hours/month

### The problem
Shopify store owners with 500+ SKUs need unique, SEO-optimized product descriptions. They were paying agencies $15-25 per description or using generic templates that hurt their rankings.

### The solution
A Python pipeline that:
1. Pulls product data via Shopify Admin API (title, variant specs, images, tags)
2. Feeds structured prompts to GPT-4 with few-shot examples per category
3. Runs output through a custom quality filter (checks for hallucinated specs, keyword stuffing, brand voice consistency)
4. Pushes approved descriptions back via API

### The stack
- **Core:** Python 3.11, FastAPI, Celery + Redis queue
- **LLM:** OpenAI GPT-4 (switched from 3.5-turbo after quality issues)
- **Hosting:** Railway ($45/month for worker + API)
- **Monitoring:** Sentry + custom Slack alerts for failure rates >2%

### Pricing model
- $0.12 per description generated (my cost: ~$0.03)
- Minimum 100 descriptions/month retainer
- 5 clients at 300-800 descriptions/month each

### The honest limitation
**Image-heavy products (furniture, apparel) still need human review.** The model hallucinates materials, dimensions, and care instructions from product photos about 12% of the time. I built a confidence scorer that flags low-confidence outputs for manual review, but it adds latency. For pure spec-driven categories (electronics, supplements, hardware), it's 99% hands-off.

---

## Hustle 2: Lead Enrichment for B2B Agencies

**Monthly revenue:** ~$1,100  
**Time to build:** 4 weeks  
**Ongoing maintenance:** 1-2 hours/month

### The problem
Outbound agencies buy lead lists (Apollo, ZoomInfo, LinkedIn Sales Navigator exports) but get 40-60% bounce rates and missing decision-maker data. They were manually researching each lead — 15-20 minutes per contact.

### The solution
A multi-source enrichment waterfall that runs on a schedule:

```
Input CSV → Validate emails (ZeroBounce) → 
Enrich company (Clearbit) → 
Find decision makers (Apollo + LinkedIn scraping via Proxycurl) → 
Verify roles/titles (GPT-4 classification) → 
Output enriched CSV + Notion database sync
```

### The stack
- **Orchestration:** n8n self-hosted on Hetzner VPS ($12/month)
- **APIs:** ZeroBounce ($0.003/email), Clearbit ($199/month for 250k), Proxycurl ($299/month)
- **LLM:** GPT-3.5-turbo for role classification (cheap, accurate enough)
- **Delivery:** Auto-sync to client Notion/Airtable via webhook

### Pricing model
- $0.08 per enriched lead (my blended cost: ~$0.035)
- Monthly subscriptions: 3 agencies at 2,000-5,000 leads/month
- One-time bulk jobs at $0.12/lead

### The honest limitation
**LinkedIn scraping is a cat-and-mouse game.** Proxycurl handles most anti-bot measures, but 2-3 times per year they change something that breaks enrichment for 24-48 hours. I've lost one client over this. Now I maintain a fallback to Apollo-only enrichment (lower coverage, higher reliability) and communicate the trade-off upfront.

---

## Hustle 3: Content Repurposing Pipeline for Podcasters

**Monthly revenue:** ~$500  
**Time to build:** 3 weeks  
**Ongoing maintenance:** 30 min/month

### The problem
Podcasters with 10k+ downloads/episode know they should repurpose content but don't have time. They were paying editors $200-400/episode for clips, show notes, blog posts, and social threads.

### The solution
A Whisper + GPT-4 pipeline triggered by RSS feed:

1. New episode detected → download audio (yt-dlp)
2. Transcribe with Whisper large-v3 (local GPU)
3. Segment by speaker/topic using pyannote.audio diarization
4. Generate: show notes, 5 tweet thread, 3 LinkedIn posts, 1 blog post, 3 Shorts/Reels scripts
5. Deliver to client Google Drive folder + Notion content calendar

### The stack
- **Transcription:** Whisper large-v3 on RunPod A100 ($0.34/hr, ~$8/month)
- **Diarization:** pyannote.audio (free, runs on same GPU)
- **LLM:** GPT-4 for all generation (structured outputs via JSON schema)
- **Trigger:** Cron job checking RSS every 2 hours
- **Delivery:** Google Drive API + Notion API

### Pricing model
- $49/episode (my cost: ~$3.20)
- 4 recurring clients at 2-4 episodes/month
- No retainer — pure per-episode billing

### The honest limitation
**Accented speakers and crosstalk break diarization.** Whisper handles accents well, but pyannote splits speakers incorrectly 15-20% of the time when hosts talk over each other. The downstream GPT prompts get confused by misattributed quotes. I added a "speaker confidence" threshold that falls back to "Host/Guest" generic labels when diarization confidence <0.7, but it makes the output feel less polished. Clients notice.

---

## What I'd Do Differently

**Start with distribution, not automation.** My first version of the product description generator sat unused for two months because I built the engine before finding clients. The lead enrichment and content pipeline both had paying customers before I wrote a line of production code.

**Charge for outcomes, not API calls.** Early on I priced per-API-call. Clients don't care about token counts. They care about "descriptions that rank" or "leads

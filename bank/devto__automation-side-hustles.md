# Automation side hustles

# How I Built Three Automation Side Hustles That Pay My Rent

I didn't set out to build a portfolio of automated income streams. I just got tired of doing the same repetitive tasks for clients and started asking: "What if this ran without me?"

Three years later, three systems cover my rent. Here's exactly how each one works, what it costs to run, and where they break.

---

## Hustle 1: E-commerce Product Description Generator

**Monthly revenue:** $1,200–$1,800  
**Time to build:** 6 weeks  
**Ongoing maintenance:** 2 hours/month

### The problem
Shopify store owners with 500+ SKUs hate writing product descriptions. They'll pay $3–$5 per SKU for decent copy, but agencies charge $15–$25 and take weeks.

### The stack
- **Frontend:** Simple Next.js dashboard (Vercel free tier)
- **Backend:** Python FastAPI on Railway ($5/month)
- **LLM:** GPT-4o-mini via API (~$0.00015 per 1K tokens)
- **Queue:** Redis + BullMQ for batch jobs
- **Auth:** Clerk free tier (up to 10K MAU)
- **Payments:** Stripe Connect for marketplace payouts

### How it works
1. Store owner installs the Shopify app (OAuth, 3 clicks)
2. Selects products needing descriptions
3. Chooses tone: "technical," "lifestyle," "minimalist," "conversion-focused"
4. System pulls product data (title, vendor, tags, images via alt text)
5. Batched prompts sent to GPT-4o-mini with few-shot examples per tone
6. Results written back via Shopify Admin API
7. Owner reviews/edits in dashboard, clicks "Publish All"

### The numbers
- Average job: 200 SKUs
- API cost per job: ~$0.40
- Charge: $3.50/SKU = $700/job
- Net per job: ~$650 after Stripe fees, hosting, domain
- 2–3 jobs/month = rent covered

### The limitation
**Image-heavy products (furniture, art, clothing) still need human eyes.** The alt text rarely captures texture, fit, or room context. I added a "flag for review" toggle, but 15% of SKUs still get manual edits. Can't fully automate visual judgment.

---

## Hustle 2: Lead Enrichment for Cold Email Agencies

**Monthly revenue:** $800–$1,400  
**Time to build:** 4 weeks  
**Ongoing maintenance:** 1 hour/month

### The problem
Agencies buy lead lists (Apollo, ZoomInfo, Lusha) but get 30–40% bounce rates and missing data points: company size, tech stack, funding stage, hiring signals.

### The stack
- **Worker:** Cloudflare Workers (free tier: 100K requests/day)
- **Data sources:** 
  - Clearbit API (company enrichment) — $99/month for 2,500 credits
  - Hunter.io (email verification) — $49/month for 5,000 verifications
  - BuiltWith API (tech stack) — $295/month for 10K lookups
  - Crunchbase API (funding) — free tier 50/day, then $29/month
- **Storage:** Cloudflare D1 (SQLite, free)
- **Delivery:** Webhook to agency's Google Sheet or Airtable

### How it works
1. Agency POSTs CSV/JSON with domains or emails to `/enrich`
2. Worker fans out to 4 APIs in parallel (Promise.allSettled)
3. Merges results, deduplicates, scores confidence
4. Returns enriched JSON + webhook callback
5. Agency pays per successful enrichment ($0.15/record)

### The numbers
- Average batch: 5,000 records
- API costs per batch: ~$180 (Clearbit + Hunter + BuiltWith)
- Revenue per batch: 5,000 × $0.15 = $750
- Net: ~$550/batch
- 2–3 batches/month from 4 recurring agency clients

### The limitation
**Data freshness decays fast.** Company size, tech stack, funding — all change quarterly. Agencies re-enrich lists every 90 days, which is recurring revenue, but I can't guarantee accuracy beyond the API's last update. BuiltWith especially lags 60–120 days on tech stack changes.

---

## Hustle 3: Content Repurposing Pipeline for Course Creators

**Monthly revenue:** $600–$1,000  
**Time to build:** 3 weeks  
**Ongoing maintenance:** 3 hours/month

### The problem
Course creators record 2–4 hour workshops. They want: 8–10 TikTok/Reels clips, a blog post, a newsletter, 5 tweet threads, LinkedIn carousel. Manual editing takes 6–8 hours per workshop.

### The stack
- **Video processing:** ffmpeg on Modal.com (GPU seconds, ~$0.0001/sec)
- **Transcription:** Whisper large-v3 via Modal (free tier covers ~10 hrs/month)
- **LLM:** Claude 3.5 Sonnet for chunking + formatting ($3/month API)
- **Clip selection:** Custom heuristic (engagement markers: volume spikes, pace changes, keyword density)
- **Captioning:** Auto-generated SRT + manual review UI (React + Tailwind)
- **Scheduling:** Buffer API (free tier: 10 posts/month per channel)

### How it works
1. Creator uploads MP4 to dashboard (presigned S3 URL, 5 GB limit)
2. Whisper transcribes with word-level timestamps
3. Claude segments transcript into "atomic ideas" (self-contained 30–90 sec concepts)
4. Heuristic scores each segment: keyword density + silence gaps + speaker energy
5. Top 10 segments auto-clipped with ffmpeg (vertical crop, captions burned in)
6. Creator reviews in dashboard, toggles clips on/off, edits captions
7. One click pushes to Buffer queue across 4 platforms

### The numbers
- Average workshop: 2.5 hours → 12 atomic ideas → 8 usable clips
- Modal compute per workshop: ~$0.80
- Claude API: ~$0.1

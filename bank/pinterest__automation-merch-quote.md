# Automation merch quote

# How I Automated Quote Merch Designs and Cut Production Time by 80%

I used to spend three hours per quote design. Now it takes twelve minutes.

## The Problem I Was Solving

Running a print-on-demand shop means churning through hundreds of text-based designs. Motivational quotes, sarcastic one-liners, niche hobby sayings — each one needed font pairing, hierarchy decisions, spacing adjustments, and export in five different aspect ratios. Doing that manually for 50 designs a week was eating my evenings.

## The Stack That Actually Works

**Airtable** as the quote database. One table with columns: Quote Text, Author, Niche Tag, Tone (motivational/sarcastic/minimal), Status.

**Make (formerly Integromat)** handles the orchestration. When a record hits "Ready" status, the scenario triggers.

**Canva API** does the heavy lifting. I built a master template with:
- Three text boxes (quote, attribution, hashtag line)
- Pre-set font pairs: Montserrat Bold / Source Serif Pro for motivational, Anton / Roboto Mono for sarcastic, Playfair Display / Inter for minimal
- Auto-resize logic via Canva's `fit` parameter
- Brand color palette locked to hex codes

**Placeit API** generates the mockups. Same scenario pushes the exported PNGs through Placeit's t-shirt, mug, and poster endpoints.

**Google Drive** stores everything organized by niche/date for upload.

## The Exact Flow

1. I dump 50 quotes into Airtable on Sunday (takes 20 minutes with a CSV import)
2. Filter view shows only "Ready" records
3. Make scenario runs every 15 minutes, picks up 5 records per run to stay under API limits
4. Canva creates 5 aspect ratios per design: 4500×5400 (tee), 3600×3600 (mug), 2400×3600 (poster), 1080×1080 (IG), 1080×1920 (Story)
5. Placeit returns 15 mockup images per quote
6. All files land in Drive folders: `/Merch Output/[Niche]/[Quote ID]/`

Total hands-on time per batch: 20 minutes setup, then walk away.

## Numbers That Matter

- **Before:** 3 hours × 50 designs = 150 hours/month
- **After:** 20 minutes setup + 2 hours monitoring = ~10 hours/month
- **Error rate:** 3% (mostly Canva API timeouts on complex quotes)
- **Cost:** $29/month Make + $119/year Canva Pro + $0.08 per Placeit mockup
- **Revenue impact:** 4x design output, same conversion rates

## The Limitation Nobody Mentions

Canva's API doesn't support true vertical text centering when line counts vary. A three-line quote centers perfectly. A one-line quote sits 40 pixels too high. I patch this with a Make function that calculates line count from character length and average character width, then adjusts the `y` coordinate before the API call. It works 94% of the time. The other 6% I catch in the monitoring phase and fix manually.

If you need perfect typography every single time without review, this isn't it. But if you need 200 solid designs this week instead of 50, it's the only thing that scales.

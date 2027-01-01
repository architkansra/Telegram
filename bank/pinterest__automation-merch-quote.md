# Automation merch quote

# How I Automate Quote-Based Merch Designs Without Losing My Mind

I used to spend three hours every Sunday manually typing quotes into Canva templates, exporting PNGs, uploading to Printful, then copying SKUs into a spreadsheet. Last month I processed 347 designs in forty-five minutes. Here's the exact system.

## The Stack That Actually Works

**Airtable** as the brain. One base with three tables: Quotes (source text, niche, character count), Templates (Canva template IDs, product mappings), and Queue (status, batch number, export URL).

**Make (formerly Integromat)** for the orchestration. Not Zapier — Make handles iterative loops and array aggregation without timing out on large batches.

**Canva API** via a custom app I registered. The free tier gives 500 calls monthly; I stay under 300. Paid tier is $30/month for 5,000 if you scale.

**Printful API** for product creation and mockup generation. Their sandbox environment lets you test without charging your card.

## The Quote Pipeline

**Step 1: Source curation.** I keep a private Notion database of 2,100+ quotes scraped from Project Gutenberg, public domain speeches, and Creative Commons collections. Each entry tagged by niche (stoicism, coding humor, gym motivation, etc.) and character count. Under 120 characters works best for chest prints; 160-200 for poster backs.

**Step 2: Airtable filter view.** "Ready for batch" view shows quotes where `Character Count < 120` AND `Niche = "stoicism"` AND `Status = "New"`. I check 50 at a time, tick a checkbox, done.

**Step 3: Make scenario triggers.** Webhook from Airtable "When record updated" → runs scenario. The scenario:
- Pulls quote text and niche
- Looks up matching Canva template ID from Templates table (I have 12 templates per niche: 4 for tees, 3 for mugs, 3 for posters, 2 for totes)
- Calls Canva API: `POST /designs/from-template` with template ID + text replacement payload
- Polls Canva until `status = "success"` (usually 8-12 seconds)
- Downloads exported PNG at 300 DPI, transparent background
- Uploads to Printful via `POST /sync-products` with variant mapping
- Stores Printful product ID and mockup URLs back in Airtable
- Moves quote status to "Published"

**Step 4: Mockup review.** Every Friday I open the "Published this week" view in Airtable, click each mockup URL. Takes ten minutes. Reject rate is under 3% — usually font overflow on long quotes.

## Numbers That Matter

- **Setup time:** 6 hours over two weekends (including Canva app review wait)
- **Monthly cost:** $30 Canva Pro + $9 Make Core + $0 Printful (pay per order)
- **Throughput:** 50 designs in 12 minutes once triggered
- **Error rate:** 1.2% (mostly Canva API rate limits on bursts)
- **Revenue impact:** Added $400-600/month passive from designs I'd never have made manually

## The Honest Trade-off

**You lose creative control on individual pieces.** The automation uses fixed templates — same font, same layout, same text positioning every time. A human designer would kern "WISDOM" differently than "COURAGE." The system doesn't know that. I accept this because volume compounds: 300 decent designs beat 12 perfect ones. But if your brand lives on typographic nuance, this approach will feel soulless. I keep a manual "hero collection" for flagship products and automate the long tail.

## One Maintenance Task

Every quarter I audit the Canva template IDs. Canva occasionally deprecates template versions — API returns 404 on old IDs. I have a Make scenario that pings all 144 template IDs monthly and flags dead ones in Airtable. Takes five minutes to swap in new template IDs. Skip this and your pipeline silently fails.

---

**Want the Make blueprint?** I exported the scenario JSON — 47 modules, commented. Drop your email in the Airtable form linked in my bio and I'll send it. No sequence, no upsell, just the file.

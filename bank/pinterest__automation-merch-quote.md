# Automation merch quote

# How I Automated 300+ Quote Merch Designs Without Losing My Mind

I used to hand-place every quote on every product mockup. One design took me twelve minutes minimum — find the quote, pick a font, center the text, adjust line breaks, export PNG, upload to Printful, write the listing. Four products an hour on a good day. My wrist hated me.

Then I built a pipeline that cranks out 300+ unique quote designs in a weekend. Here's the exact setup.

## The Stack

**Google Sheets** — master quote database. Columns: Quote, Author, Category, Character Count, Status, Product Tags, Date Added. I keep 2,000+ quotes in there, tagged by niche (stoicism, mom life, gym humor, developer jokes).

**Airtable** — visual interface for the same data. Kanban view lets me drag quotes through "Approved → Queued → Processing → Ready → Published." The gallery view shows thumbnails so I spot duplicates instantly.

**Python script** (runs locally, scheduled via cron) — pulls "Queued" records via Airtable API, generates designs, pushes mockup URLs back to Airtable. Core libraries: `pillow` for text rendering, `requests` for Printful mockup API, `python-dotenv` for secrets.

**Printful API** — generates product mockups programmatically. I hit their `/mockup-generator/create` endpoint with the design file and product variant IDs. Returns a CDN URL I store in Airtable.

**Zapier** — watches Airtable for "Ready" status, pushes to Shopify via their API with title, description, tags, price rules. Also fires a Pinterest pin creation via the Pinterest API.

Total monthly cost: $19 (Airtable Pro) + $0 (Printful API) + $0 (Python on my machine) + $29 (Zapier Professional for 2,000 tasks). Under $50/month for infinite scale.

## The Generation Logic

The Python script does three passes per quote:

**Pass 1 — Typography fit.** Measures character count. Under 80 chars: single line, 72pt Montserrat Bold. 80–160: two lines, 54pt. Over 160: three lines, 42pt with 1.3 line height. All centered horizontally, vertically centered on a 4500×5400px canvas (Printful's sweet spot for DTG).

**Pass 2 — Style variants.** Each quote gets four treatments:
- Clean white text on solid brand color (#1a1a2e, #16213e, #0f3460, #e94560)
- White text with subtle texture overlay (paper grain PNG at 15% opacity)
- Handwritten font (Amatic SC) on textured kraft background
- Minimal serif (Playfair Display) with decorative ampersand flourish

That's four distinct SKUs per quote. 300 quotes = 1,200 listings.

**Pass 3 — Mockup batching.** Script chunks 50 products per API call to Printful (their rate limit). Stores returned mockup URLs in Airtable: `mockup_front`, `mockup_lifestyle`, `mockup_flatlay`. I only use front and lifestyle for Pinterest; flatlay sits there for future A/B testing.

## Quality Control That Doesn't Scale Linearly

I review every design in Airtable gallery view — takes 3 seconds each. Zoom in on text rendering. Check for orphan words ("the" alone on last line). Verify contrast ratio passes WCAG AA (I hardcoded a luminance check in the script, but edge cases slip through).

Rejection rate: ~4%. Mostly quotes with weird punctuation that breaks line wrapping. I fix those manually in Photoshop (takes 30 seconds) and re-upload the single asset.

## The Pinterest Automation

Zapier creates pins with:
- Title: first 60 chars of quote + " | " + niche keyword
- Description: full quote + author + 3 hashtags + link to Shopify collection
- Image: lifestyle mockup URL from Airtable
- Board: mapped by category (stoicism → "Daily Stoic Wisdom", gym → "Lift Heavy Quotes")

I batch-schedule 50 pins/day via Tailwind (connected to Pinterest API). No manual pinning since 2021.

## One Honest Trade-off

The system creates *competent* designs, not *remarkable* ones. Every quote gets the same four templates. A human designer would vary hierarchy, play with negative space, pair fonts intentionally. My conversion rate on automated designs: 2.1% visitor-to-purchase. Hand-crafted bestsellers: 4.7%. 

I accept that gap because volume compensates. 1,200 listings at 2.1% beats 50 listings at 4.7%. But I still hand-design the top 20 quotes per quarter — the ones with search volume data proving they're worth the hour each.

## What I'd Change Next Time

I'd build the text rendering in Figma's API instead of Pillow. Pillow's text shaping is primitive — no proper kerning, no OpenType features, ligatures break randomly. Figma's engine handles typography correctly. The migration would take a weekend and eliminate 90% of my manual fixes.

---

**Current numbers:** 1,847 live SKUs across 3 Shopify stores. 12,400 Pinterest followers combined. $3,200–$4,100/month net after ad spend (I run zero ads; all organic Pinterest traffic). The Python script runs every Saturday 6 AM. I drink coffee, scan Airtable for red flags, approve the batch. Done by 6:45.

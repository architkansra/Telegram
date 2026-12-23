# Automation merch quote

# How I Automate Quote-Based Merch Designs Without Losing My Mind

I used to spend three hours hand-placing text on shirt templates. Now the same batch takes forty minutes. Here's the exact workflow.

## The Stack That Actually Works

**Primary tools:**
- **ChatGPT Plus** ($20/month) for quote generation and variation
- **Canva Pro** ($12.99/month) for bulk design via CSV upload
- **Printful** or **Printify** for fulfillment — I use Printful for US customers, Printify for EU
- **Google Sheets** (free) as the bridge between text and design

**Optional but helpful:**
- **Midjourney** ($10/month) for background textures — only if you want illustrated quotes
- **Zapier** free tier — connects Sheets to Canva if you skip manual CSV

Total monthly cost: **$42.99** before any Midjourney. That's it.

## Step-by-Step: From Blank Sheet to 50 Listings

### 1. Build Your Quote Database (15 minutes)

Open Google Sheets. Columns: `Quote`, `Author`, `Category`, `Font_Style`, `Background_Type`.

I keep 200+ quotes across six categories: stoic, gym, dev humor, mom life, dog dad, and "don't talk to me before coffee." Each category gets its own font pairing — **Montserrat + Playfair Display** for stoic, **Bebas Neue + Roboto** for gym, **Comic Neue + Nunito** for mom life. Don't guess. Pick two fonts per niche and lock them.

### 2. Generate Variations in ChatGPT (10 minutes)

Prompt I use:

> Give me 30 short quotes (under 12 words each) for [category]. Tone: [specific tone]. No clichés. Each on its own line. Format: "Quote text" — Author

Example for dev humor: "Tone: dry, self-deprecating, speaks to debugging at 2 AM."

Paste output into the `Quote` column. Split author into `Author` column with `=SPLIT(B2, "—")`. Clean up manually — takes three minutes.

### 3. Design One Master Template in Canva (20 minutes)

Create a 4500×5400 px canvas (Printful's standard for all-over print). Place:
- Text box for quote (centered, max width 3800px)
- Text box for author (smaller, below quote, italic)
- Placeholder rectangle for background (locked layer)

**Critical:** Name the text layers exactly `Quote_Text` and `Author_Text` in Canva's layer panel. The bulk create feature matches by layer name.

Save as "Master_Quote_Template."

### 4. Bulk Create via CSV (5 minutes)

File → Bulk Create → Upload CSV → Connect data:
- `Quote` column → `Quote_Text` layer
- `Author` column → `Author_Text` layer

Hit "Generate 50 designs." Canva spits out 50 pages in one file. Review for line breaks — about 10% need manual width adjustment. Fix those, download as PNG (transparent background if you're doing DTG).

### 5. Upload to Printful/Printify (15 minutes)

Use their bulk upload CSV. Columns needed: `SKU`, `Title`, `Description`, `Tags`, `Image_URL`.

I host images on a private Cloudflare R2 bucket ($0.015/GB) — gives me direct URLs that never expire. If you skip this, you'll re-upload images every time you tweak a design.

**Title formula:** `[Quote Category] Quote T-Shirt | "[First 5 words of quote]..."`

**Tags:** 13 max. I use: category, quote, typography, minimalist, gift, [niche], unisex, cotton, premium, printed, USA, fast-shipping, bestseller

## The Numbers That Matter

| Metric | My Average |
|--------|------------|
| Designs per hour | 75 |
| Listing time per design | 45 seconds |
| Monthly new listings | 200-300 |
| Conversion rate (quote tees) | 2.8% |
| Return rate | 4.1% (mostly sizing) |

## One Honest Limitation

**This workflow produces competent, not remarkable, designs.**

The quotes are solid. The typography is clean. But every design looks like it came from a template — because it did. My best-selling shirt this year ($3,400 in profit) was a hand-lettered "debugging is just removing bugs you added" design I spent two hours on in Procreate. The automated batch? Steady $200-400/month across 80 designs, but no breakout hits.

If you want scale, automate. If you want a winner, design by hand. I do both — 80% automated volume, 20% manual bets.

## Maintenance Reality

- **Monthly:** Add 30-50 new quotes to the sheet (15 min)
- **Quarterly:** Refresh font pairings for two categories (30 min)
- **Yearly:** Audit Printful vs Printify pricing — they shift margins silently

That's the system. No magic. Just a spreadsheet, a template, and the discipline to keep feeding it.

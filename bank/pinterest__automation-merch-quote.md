# Automation merch quote

# How I Automate Quote Merch Designs Without Losing My Mind

I used to spend three hours hand-placing text on mugs. Now a Python script does 200 in 40 minutes while I make coffee.

## The Stack That Actually Works

**Design layer:** Canva API (Pro plan, $120/year) + a custom template I built in 2019. One master file: 12×12 inches, 300 DPI, safe zone guides baked in. Text boxes are named `quote_top`, `quote_bottom`, `author_line` — the API only touches those three.

**Quote source:** A local SQLite database with 4,800 vetted quotes. Each row: `text`, `author`, `category`, `character_count`, `line_break_hint`. I scraped Project Gutenberg public domain works, filtered for lines under 140 characters, then manually tagged 200 categories (stoicism, parenting, dev humor, etc.). Took two weekends.

**Automation script:** 180 lines of Python. Reads a CSV queue (`sku, quote_id, product_type, color_hex`), pulls the quote, calculates font size dynamically (formula: `min(96, 1200 / max(len(line1), len(line2)))`), pushes to Canva, exports PNG, renames file to `SKU_front.png`, drops in `/ready-to-upload/`.

**Upload:** Merch by Amazon API (invite-only, applied 2021, got access 2023) + Printful API for Shopify. Separate scripts per platform because their variant structures don't match. Merch needs `size, color, marketplace`; Printful needs `variant_id, printfile_url`.

## Numbers That Matter

- **Template build time:** 6 hours upfront
- **Quote database cleanup:** 14 hours
- **Script writing/debugging:** 22 hours over three weeks
- **Current throughput:** ~1,200 designs/week
- **Rejection rate:** 3.2% (mostly trademark flags on "just do it" type phrases)
- **Monthly API costs:** $47 (Canva Pro + server + Printful webhook hosting)

## The One Thing That Still Breaks

Font rendering. Canva's API doesn't expose letter-spacing or line-height controls. A 12-word quote on a toddler tee sometimes wraps to three lines and clips the safe zone. My fix: a post-export check using Pillow that measures text bounding boxes and re-runs the design with `font_size - 4` if any glyph touches the 0.125" margin. Adds 8 seconds per design. Works 94% of the time. The other 6% I catch manually on Sunday mornings.

## What I'd Do Differently

Start with a headless browser (Playwright) driving Canva's web UI instead of the official API. The API misses 40% of text effects (curve, outline, shadow) that make designs sell. I migrated last quarter — 300 lines of brittle selectors, but conversion on new listings jumped 18%.

---

*Running this on a $6/month DigitalOcean droplet. Zero maintenance since March.*

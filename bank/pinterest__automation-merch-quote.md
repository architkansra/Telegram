# Automation merch quote

# How I Automate Quote Merch Designs for Pinterest Without Losing My Mind

I used to spend three hours on a single quote design. Now I batch fifty in an afternoon. Here's the system that actually works.

## The Problem I Was Solving

Quote merch sells. People buy "Progress over perfection" on mugs, "Done is better than perfect" on shirts, "Your only limit is you" on posters. But designing each one from scratch? Unsustainable. I was burning 20+ hours a week just on text layout, font pairing, and exporting PNGs at 300 DPI for Printful, Redbubble, and Teepublic simultaneously.

## The Stack That Stuck

**Core automation:** Canva Pro + their Bulk Create feature (paid tier, $12.99/month).  
**Data source:** Google Sheets — one column for quotes, one for niche tags, one for target platform dimensions.  
**Export pipeline:** Canva → local folder → Hazel (macOS automation, $42 one-time) renames files by SKU → uploads to each POD platform via their CSV bulk uploader.

**Fonts I rotate:**  
- Montserrat Alternates (headlines)  
- Source Serif Pro (body quotes)  
- Permanent Marker (handwritten vibe)  
- Space Mono (tech/minimal niche)

I keep a master Canva template per product type: 4500×5400px for shirts, 3000×3000px for mugs, 2400×3600px for posters. Each template has locked safe zones, centered text boxes, and placeholder variables connected to the Sheets columns.

## The Actual Workflow

**Monday morning, 30 minutes:**  
Pull 200 quotes from my running Notion database (filtered by niche: stoicism, coding, parenting, gym). Paste into Sheets. Add niche tags. Run a quick duplicate check with `=COUNTIF(A:A,A1)>1`.

**Monday afternoon, 45 minutes:**  
Open Canva Bulk Create. Connect Sheets. Map columns: `{{quote}}` → main text box, `{{niche}}` → filename prefix. Generate. Review 200 designs in grid view — takes about 8 minutes to spot broken line breaks or overflow. Fix the 12–15 that break. Download all as PNG (transparent background for shirts, white for mugs).

**Tuesday, 20 minutes:**  
Hazel watches the download folder. Renames `quote_1.png` → `stoic-progress-over-perfection-tshirt.png` using the niche column. Moves to platform-specific subfolders. I drag each subfolder into Printful/Redbubble/Teepublic bulk uploader CSVs. Done.

**Total active time: ~95 minutes for 200 live listings.**

## The Numbers That Matter

- **Template count:** 7 (shirt, mug, poster, tote, phone case, sticker, canvas)  
- **Quotes per batch:** 150–250  
- **Platforms:** 3 POD + Pinterest (via Tailwind scheduler)  
- **Rejection rate:** ~3% (usually text too close to bleed edge)  
- **Monthly revenue from quote-only designs:** $1,800–$2,400 across platforms  
- **Time invested monthly:** ~6 hours

## The Honest Trade-off

**You lose uniqueness.** Every design shares the same layout DNA. Customers notice if they browse deep. My bestseller — "Discipline equals freedom" in Montserrat Alternates, centered, white on black — looks like 400 other listings. It sells because the quote hits, not because the design wows.

I accept this. The alternative is hand-crafting 20 designs a month and making $300. Volume beats polish in this category. But I keep a separate "premium" line — 5 designs/month, custom lettering, illustrative elements — that builds brand equity. Those take 3 hours each. They don't scale. They don't need to.

## One Guardrail That Saves Me

**Never automate the quote selection.** I curate every line. A bad quote in a perfect template still fails. A great quote in a mediocre template sells. I spend my creative energy there — reading, highlighting, filtering — not on kerning.

---

**Next step if you're starting:** Build one Canva template for your top product. Connect a 10-row Sheets test. Run Bulk Create. Fix the breaks. Upload 10. See if they sell. Then scale the pipeline.

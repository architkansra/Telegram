# Automation merch quote

# How I Automate Quote Merch Designs for Passive Income

I stumbled into this workflow after spending three months manually designing text-based products for Redbubble and Etsy. The bottleneck was always typography placement — not the quotes themselves. Here's the system that cut my design time from 45 minutes per listing to under 4.

## The Core Stack

**Quote sourcing:** I pull from a private Notion database of 2,400+ public domain and CC0 quotes, tagged by niche (stoicism, programming humor, nurse life, dog moms, etc.). No API calls — just a CSV export when I need a batch.

**Design engine:** Figma with the **Auto Layout + Variants** combo. I built one master frame: 4500×5400px at 300 DPI (Amazon Merch safe zone), with three nested auto-layout layers — quote text, attribution, decorative element. Each layer is a component with 12 variants covering font weight, alignment, and ornament style.

**Typography:** Three font pairs locked in — *Libre Baskerville + DM Sans*, *Playfair Display + Inter*, *Merriweather + Source Sans Pro*. All variable fonts, self-hosted via Figma's local fonts feature. Zero licensing risk.

**Automation:** A Python script (280 lines) reads the CSV, picks a random variant per quote, swaps text via Figma's REST API, exports PNG + transparent WebP, and names files `sku-niche-quoteid.png`. Runs in 90 seconds for 100 designs.

## The Workflow in Practice

1. **Monday morning:** Filter Notion for "untagged" quotes → tag 50 for a niche (say, "vintage camping") → export CSV
2. **Run script:** `python generate.py --niche vintage-camping --batch 50 --style rustic`
3. **Review:** Open the output folder, delete 3–5 clunkers (usually attribution too long for the frame)
4. **Upload:** Drag remaining 45–47 files into Merch by Amazon / Redbubble bulk uploader
5. **Metadata:** Run a second script that reads filenames, writes titles/bullets/keywords to a CSV matching each platform's template

## Numbers That Matter

- **Setup time:** 6 hours to build the Figma system + scripts (one-time)
- **Per-batch time:** 12 minutes end-to-end for 50 listings
- **Rejection rate:** ~4% (mostly trademark flags on accidental brand names in quotes)
- **Monthly revenue:** $380–$620 across 1,200 live designs, 80% from 20% of niches
- **Cost basis:** $0 — Figma free tier, Python, public domain text

## The Honest Trade-off

This system produces *competent* designs, not *remarkable* ones. The auto-layout constraints mean every quote gets the same visual rhythm — safe for volume, invisible in search. My best-selling designs (the ones doing $15–$40/mo each) were hand-tweaked after the batch run: kerning adjusted, ornament swapped, color pulled from a palette instead of the default charcoal. Automation gets you to 80% quality at 5% effort. The last 20% still needs human eyes, and that's where the money separates from the noise.

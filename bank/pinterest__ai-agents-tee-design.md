# AI agents tee design

# How I Use AI Agents to Design Tees That Actually Sell

I've been running a print-on-demand shop for three years. The first two were a grind of manual mockups, endless keyword research, and designs that sat at zero sales for months. Last year I started treating AI agents like junior designers instead of magic wands. Revenue doubled. Not because the art got better—because the *process* got faster and the data got cleaner.

Here's the exact workflow I run every week.

## The Agent Stack I Actually Pay For

**Midjourney v6** for concept generation. I keep a private Discord server with four channels: `rough-concepts`, `refined`, `approved`, `archived`. Each design gets a unique job ID so I can trace back to the exact prompt.

**ChatGPT-4o** for copy, SEO tags, and variant planning. I feed it my sales data CSV monthly. It spots patterns I miss—like "vintage sunset" outperforming "retro sunset" by 3.2x on the same base design.

**Canva Pro** for final composition. The AI plugins are fine for backgrounds, but I still place text manually. Kerning matters on a 12-inch chest print.

**Printful's API** connected to a Google Sheet via Make (formerly Integromat). When a design hits "approved" status, the agent pushes mockups to all five product types, generates SKUs, and queues the listing draft in Shopify.

Total monthly tool cost: $147. The Make scenario runs on the free tier.

## My Prompt Template (Copy This)

I don't improvise prompts. I use a structured template in a Notion database. Every field maps to a variable the agent reads.

```
Style: [minimal / vintage / distressed / typographic / illustrative]
Subject: [specific noun phrase, e.g. "cassette tape with unspooled ribbon"]
Palette: [hex codes or "monochrome" or "duotone: #1a1a2e + #e94560"]
Composition: [centered chest / pocket left / oversized back / all-over]
Texture: [none / halftone / crackle / screen-print bleed / risograph grain]
Negative: [text, watermark, signature, frame, border, mockup, model, background]
Aspect: 4:5 for IG, 1:1 for square, 3:4 for Pinterest
Version: --v 6 --stylize 250 --chaos 15 --quality 2
```

Example filled row:
```
Style: vintage
Subject: 1980s boombox with cassette door open, pencils tucked in handle
Palette: duotone: #0d0d0d + #ff6b35
Composition: centered chest
Texture: crackle + halftone 35lpi
Negative: text, watermark, signature, frame, border, mockup, model, background
Aspect: 3:4
```

I generate 20 variations per concept. Takes 12 minutes. I save the four best job IDs to the Notion row.

## The Curation Rule That Saves Me Hours

**If I wouldn't wear it, I don't list it.**

Sounds obvious. But when you're staring at 80 generated images, fatigue sets in. I built a simple filter in the Make scenario: any design that doesn't get my manual "✅" reaction in Discord within 48 hours gets auto-archived. No exceptions. This killed my habit of "maybe this will work" listings that dilute shop authority.

## Keyword Research Without Tools

I don't pay for Merch Informer or eRank. I use the agent for this:

1. Export last 90 days of Shopify search terms report (CSV)
2. Upload to ChatGPT with prompt: *"Cluster these search terms by intent. Identify 10 high-volume low-competition phrases where my conversion rate exceeds 3%. Output as CSV with columns: phrase, monthly_search_estimate, competition_score, my_conversion_rate."*
3. Cross-reference against my design database. Gaps become next week's briefs.

Last cycle this surfaced "analog horror aesthetic" at 2,400 monthly searches with 0.8 competition score. I had zero designs targeting it. Three designs later, that cluster does $340/month gross.

## The Variant Strategy That Doubles Listing Efficiency

One strong concept = five listings minimum.

| Variant | Change | Typical Lift |
|---------|--------|--------------|
| Base | Original | 1.0x |
| Colorway | Swap accent color to trending palette | +0.4x |
| Placement | Move to pocket / back / sleeve | +0.3x |
| Distress | Add heavy crackle texture | +0.5x |
| Typography | Add minimal text phrase | +0.6x |

I automate variant generation in the Make scenario. The agent reads the approved design's prompt, modifies only the `Palette` or `Texture` field, regenerates, and creates the new listing draft. I review 20 variants in 15 minutes instead of 3 hours.

## Pricing Math I Run Monthly

```
Base cost (Printful Bella+Canvas 3001): $11.25
Target margin: 2.8x
List price: $31.50 → rounds to $31.99
After fees (Shopify 2.9% + $0.30, Printful fulfillment): ~$18.40 net
Profit per unit: $7.15
```

I adjust list price quarterly based on the agent's analysis of conversion rate vs. margin curves. Last adjustment: dropped $2 on vintage distressed tees (conversion jumped 18%), raised $3 on minimal typographic (conversion held, margin improved).

## One Honest Limitation

**The agent cannot taste-test.**

It generates technically competent designs that hit every spec. But it doesn't know that the specific shade of burnt orange I used last October triggered a copyright claim from a band's merch team. It doesn't feel the cultural cringe of a phrase that was funny in 2019 but reads as "how do you do fellow kids" now.

I still have to look at every approved design with human eyes. The agent reduces 4 hours of work to 30 minutes. It doesn't eliminate the 30 minutes. If you skip the review, you will eventually publish something that gets your shop flagged or your account suspended.

## Weekly Time Breakdown

- Monday 9:00-9:45: Generate concepts from keyword gaps (agent does heavy lift)
- Monday 9:45-10:15: Curate, react in Discord,

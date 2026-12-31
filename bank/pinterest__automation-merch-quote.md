# Automation merch quote

# How I Automate Quote-Based Merch Designs Without Losing the Human Touch

I used to spend three hours hand-lettering a single quote for a t-shirt design. Now the same workflow takes me forty-seven minutes from blank canvas to five Pinterest-ready pins. The difference isn't magic — it's a specific pipeline I built after wasting six months on tools that promised "one-click designs" and delivered generic garbage.

## The Pipeline That Actually Works

**Step 1: Quote sourcing (fifteen minutes)**
I keep a Notion database of 340+ quotes I've personally vetted — not scraped. Each entry has: the quote, author, character count, niche tags (stoicism, mom-life, developer-humor), and a "visual potential" score 1-5. I only pull quotes scoring 4 or 5. This eliminates the endless scrolling phase entirely.

**Step 2: Typography templating (twelve minutes)**
I built eight Figma templates — not Canva, Figma — each locked to specific dimensions: 4500x5400px for tees, 3600x3600px for mugs, 1080x1560px for Pinterest pins. Each template has pre-set text boxes with constrained widths, pre-loaded font pairs (Inter + Playfair Display, Montserrat + Merriweather, etc.), and color variables linked to a single brand palette. I duplicate, paste the quote, hit "auto-layout," done.

**Step 3: Background generation (eight minutes)**
Midjourney v6 with a very specific prompt structure: `minimalist texture background, [color palette hex codes], subtle paper grain, no gradients, no illustrations, 4500x5400 --ar 5:6 --stylize 250`. I generate twelve variations, upscale the best three in Topaz Gigapixel, import to Figma as locked bottom layers. Total cost: $0.03 per background.

**Step 4: Variant creation (seven minutes)**
Each quote gets five Pinterest pin variants:
- Full quote centered (portrait)
- Key phrase only, large type (square)
- Split across two lines with decorative divider (portrait)
- Author attribution as secondary focus (square)
- Text-only on solid brand color (portrait)

I use a Figma plugin called "Batch Styler" to swap colorways across all five variants in one click. Exports as PNG at 300 DPI.

**Step 5: Metadata automation (five minutes)**
A Python script reads the Notion entry, generates: Pinterest title (quote + "|" + niche keyword), description (first 160 chars of quote + call-to-action + three hashtags), alt text (quote + "typography design for" + product type), and writes everything to a CSV that Tailwind imports directly. Zero manual typing.

## The Numbers That Matter

- **Setup time:** 22 hours over two weekends (templates, scripts, Notion structure)
- **Per-design time now:** 47 minutes average
- **Per-design cost:** $0.12 (Midjourney credits + Topaz processing)
- **Pinterest click-through rate:** 2.8% average across 140 pins
- **Conversion to store visits:** 1.4% of clicks
- **Revenue per 100 designs:** ~$340 net after platform fees

## The Honest Trade-Off

The system strips away serendipity. Hand-lettering forced me to *feel* the rhythm of each quote — where to break lines, which words deserve weight, how negative space breathes. Automation applies rules. Rules don't know that "progress not perfection" hits different when "not" sits alone on its own line, slightly smaller, slightly lighter. I still hand-design the top 10% of quotes — the ones that make me pause. The other 90%? The pipeline handles them, and honestly, they perform fine. But they don't *sing*.

If you build this, protect the 10%. Automate the rest.

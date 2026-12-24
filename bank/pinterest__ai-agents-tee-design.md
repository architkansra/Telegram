# AI agents tee design

# How I Design T-Shirt Graphics with AI Agents (From Prompt to Print-Ready File)

I've been designing tees for print-on-demand for about three years now, and the workflow I've settled into uses AI agents at three specific choke points rather than letting them run the whole show. The point of this post is the exact sequence, with real numbers, so you can copy it.

## The stack I actually use

- **Ideation agent** — a custom GPT that generates 20 theme angles from a one-line niche prompt
- **Image agent** — Midjourney v6 for the hero graphic, with a fixed prompt template
- **Cleanup agent** — Photoshop (Beta) Generative Fill for removing artifacts and extending backgrounds
- **Vector agent** — Vectorizer.ai for the final SVG conversion
- **Mockup agent** — Placeit or Printful mockup generator for listing images

Total software cost for me: about $30/month for Midjourney + $20/month for Photoshop + $12/month for Vectorizer.ai. The rest is free tier or one-time.

## Step 1: Theme generation (5 minutes)

I don't ask the ideation agent for designs. I ask it for *angles*. My prompt is always the same shape:

> "Give me 20 t-shirt theme angles for the niche [X]. Each should be one line, punchy, and printable. Avoid licensed characters, avoid copyrighted phrases. Format as a numbered list."

I pick three angles, not one. Three because I've learned that my first pick is usually the one everyone else is also making. The second and third picks are where the money is.

## Step 2: Hero graphic generation (20 minutes)

My Midjourney template, which took me about six weeks to refine:

```
[subject], [style], t-shirt graphic design, centered composition,
transparent background, high contrast, bold silhouette, vector-style,
clean edges, no text, no watermark, isolated on white --ar 1:1 --v 6 --style raw
```

I generate 4 variations per angle, so 12 images total. I reject anything with text in it (Midjourney still sneaks letters in), anything with muddy edges, and anything that looks like a stock photo. That usually leaves me with 2-3 keepers.

## Step 3: Cleanup (15 minutes per image)

This is where I spend the most actual human attention. Photoshop Generative Fill handles three jobs:

1. Removing artifacts from the background
2. Extending the canvas so the graphic has breathing room
3. Fixing one or two details that look off

I do NOT use it to redraw faces or major elements. Every time I've tried that, the result looks like an AI image, which kills conversions on Etsy and Shopify.

## Step 4: Vector conversion (2 minutes)

Vectorizer.ai. Settings: 2 colors max for simple designs, 4-6 for complex ones. I always check the preview at 100% zoom before downloading. The free tier gives you a watermarked preview; I pay for the clean version because a watermark in a vector file will ruin a print run.

## Step 5: Mockups (10 minutes)

I build 5 listing images: front on a model, front flat lay, detail close-up, back, and a lifestyle shot. Placeit for the first three, Printful's generator for the back and lifestyle. I've tested 3 mockups vs 5 mockups on Etsy listings and the 5-mockup version converts about 40% better. Worth the extra time.

## Step 6: Listing copy (10 minutes)

The ideation agent writes the title and tags. My prompt:

> "Write an Etsy title (140 chars max) and 13 tags for a t-shirt design about [angle]. SEO-focused, no fluff, no 'amazing' or 'perfect'."

I edit the output heavily. Agents overuse adjectives and underuse specific search terms. I swap in terms I've actually seen buyers use in my shop's search analytics.

## The numbers that matter

- End to end: about 2 hours per finished design
- Hit rate: roughly 1 in 4 designs gets more than 10 sales in its first month
- My best design to date sells about 30 units a month at a $7.50 margin
- Total time investment for that one design: ~2 hours, so the ROI math works

## The honest limitation

AI agents are genuinely bad at *taste*. Every design I publish has been through my manual filter at least twice. The agent will hand you a technically competent graphic that nobody wants to wear. The fix isn't a better prompt — it's a human who has actually sold shirts deciding what ships.

If I had to cut one step, it would be mockups. If I had to keep one step human-only, it's the final keep/reject decision. That's the whole game.

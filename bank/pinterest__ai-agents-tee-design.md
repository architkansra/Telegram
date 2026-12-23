# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've designed over 200 shirts using AI agents. About 40 of them make consistent sales. The rest sit in my catalog gathering digital dust. Here's the workflow that separates the winners from the filler.

## The Agent Stack I Actually Use

**Midjourney v6** for the heavy lifting — prompt engineering takes 80% of the time. I run 4–6 variations per concept, upscale the best two, then move to **Photoshop** for separation and cleanup. **Vectorizer.ai** handles the final vector conversion for print files. **ChatGPT** writes the listing copy and suggests tag clusters.

That's it. Four tools. I've tested Stable Diffusion, DALL-E 3, Ideogram, and a dozen niche generators. They either hallucinate text too often or can't handle the halftone/gradient constraints of DTG printing.

## My Prompt Template (Steal This)

```
/imagine prompt: [subject] in [style], [color palette], isolated on solid [background color], vector art style, clean lines, minimal detail, suitable for screen printing --no text, watermark, signature, gradient, shadow, photorealistic, 3d render --stylize 250 --v 6.0
```

The `--no` parameters matter more than the positive prompts. Every hallucinated signature or subtle gradient adds 15 minutes of cleanup. I learned this after ruining a $400 test batch on a fulfillment partner who didn't catch the artifacts.

## The 3-Step Filter Before I List

**1. Thumbnail test at 150px.** If the design doesn't read as a clear shape at Pinterest pin size, it won't sell. I delete 60% of concepts here.

**2. Color count check.** More than 6 colors = screen printing surcharge or DTG mud. I flatten to 4–5 spot colors max using Photoshop's "Posterize" then manual cleanup.

**3. Niche validation.** I search the exact phrase + "t-shirt" on Etsy and Amazon. If there are 500+ results with 4.5+ stars and 100+ reviews, I skip it. If there are 20–50 results with mixed reviews, I proceed. Zero results means zero search volume — also a pass.

## One Honest Limitation

AI agents cannot reliably place text *inside* a design composition. "Retro sunset with 'GOOD VIBES' curved along the bottom" produces gibberish 95% of the time. I generate the artwork text-free, then add typography manually in Photoshop using licensed fonts. This adds 10–15 minutes per design but prevents trademark strikes and unreadable garbage.

## The Numbers That Matter

- **Time per viable design:** 45–70 minutes (prompting → cleanup → vector → listing)
- **Cost per design:** ~$0.30 in GPU credits + $0.00 in tools (I own Photoshop outright)
- **Conversion rate on validated niches:** 2.3% visitor-to-buyer over 90 days
- **Average profit per selling design:** $180–$420/month after ad spend

The designs that fail usually fail at step 2 (color count) or step 3 (niche validation). The prompting is the easy part. The discipline is what pays.

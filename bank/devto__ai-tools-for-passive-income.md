# AI tools for passive income

# The AI Tools I Actually Use to Run Three Small Passive-Income Streams

I run three small income streams that each require roughly two hours of setup work per month once they're live: a Notion template shop, a print-on-demand art storefront, and a small faceless audio channel. None of them made money in the first sixty days. All three are now profitable enough to cover my software stack and leave a few hundred dollars on top. Here is the exact system, the tools, and the part I got wrong at the start.

## What "passive" means in practice

Passive income is a misnomer for the first ninety days. What I actually built was front-loaded work: research, drafting, listing, and a feedback loop. After that, the maintenance is answering occasional customer messages, refreshing listings that stop converting, and uploading new products when I feel like it. The AI tools did not remove the work. They compressed the parts that used to take me a week into an afternoon.

## Stream one: Notion templates

**The idea:** Sell niche Notion workspaces on Gumroad. Think "freelancer client tracker" or "student semester planner," not generic "productivity dashboard."

**The workflow:**

1. **Research (manual, 20 minutes).** I search Gumroad and Etsy for the niche, sort by reviews, and note the three most common complaints in the 2-star and 3-star reviews. Those complaints become my feature list.
2. **Drafting the template (manual, 2 hours).** I build it in Notion by hand. AI is bad at Notion formulas and relation logic. I tried twice. Both times I spent longer fixing it than if I had just typed it.
3. **Copy and SEO (AI-assisted, 30 minutes).** I paste the product into Claude with this prompt shape: "Here is a Notion template for [audience]. Write a Gumroad listing with a hook, three bullet benefits, a FAQ answering the top three objections, and five SEO keywords. Tone: direct, no hype." I edit every line. The AI gives me a scaffold, not a finished page.
4. **Mockups (AI-assisted, 20 minutes).** Midjourney for lifestyle mockups of the template on a laptop screen. I use a consistent prompt prefix so the shop looks like one brand: "minimal desk setup, soft window light, [template on screen], editorial photography, 35mm."
5. **Delivery and automation.** Gumroad handles delivery. I connect it to Zapier so every sale adds the buyer to a ConvertKit tag for a follow-up sequence.

**Numbers:** My best template sells 8 to 12 copies a month at $14. The worst sells zero. I have eleven live. Net after Gumroad fees and my $20/month Notion plus $20/month Claude subscription: roughly $180 to $260 a month. One template took off after I rewrote its first line based on a customer email. That rewrite took four minutes and doubled its conversion rate.

## Stream two: print-on-demand art

**The idea:** Sell wall art on Etsy, fulfilled by Printful. No inventory, no shipping.

**The workflow:**

1. **Niche selection (manual).** I pick micro-niches: "vintage botanical prints for a kitchen" rather than "botanical prints." Broad niches are a graveyard.
2. **Image generation (AI-assisted).** Midjourney for the art, Upscayl for upscaling to print resolution. I generate in batches of 20 and keep maybe 3. The reject rate is high and I have stopped pretending it is not.
3. **Listing copy (AI-assisted).** Claude writes the Etsy title, tags, and description. Etsy's algorithm cares about the first 40 characters of the title and 13 tags. I force the prompt to front-load the keyword and output exactly 13 comma-separated tags.
4. **Fulfillment.** Printful auto-syncs. I set a 40 percent margin and forget it.

**Numbers:** 34 active listings. Average 6 to 9 sales a month at $24 to $38 each. Profit after Printful base cost and Etsy fees: around $120 to $200 a month. The honest caveat: Etsy search traffic is the whole game. When a listing stops getting impressions, I retire it rather than tweaking it forever.

## Stream three: faceless audio channel

**The idea:** Short, calm, narrated articles on a niche topic, published as audio on YouTube and as a podcast. Monetization is YouTube ad revenue plus a small sponsorship once a month.

**The workflow:**

1. **Script (AI-assisted, then human rewrite).** I outline in Notion, then have Claude draft. I rewrite the first paragraph and the last paragraph by hand. Those two paragraphs are where the voice lives. If I skip the rewrite, retention drops.
2. **Voice (AI).** ElevenLabs for narration. I cloned my own voice from a 30-minute recording. The clone is good enough that two listeners have asked if it was me. It is me, just faster.
3. **Editing (manual, 25 minutes).** Descript for cutting filler and generating captions. I do not fully automate editing because pacing is where the channel's personality is.
4. **Thumbnails and titles (AI-assisted).** Claude suggests five title variants. I pick one and A/B test it on YouTube's built-in thumbnail tester.

**Numbers:** 40 videos live. Average 1,200 to 3,000 views per video. Monthly ad revenue: $90 to $160. One monthly sponsor at $150. Total channel income: roughly $240 to $310 a month. Growth is slow and linear. There is no viral lever in this niche and I have stopped looking for one.

## The tool stack and what it costs

- Claude Pro: $20/month
- Midjourney: $10/month
- ElevenLabs Starter: $5/month
- Descript: $15/month (I could drop this and use free tools, but I have not)
- Gumroad,

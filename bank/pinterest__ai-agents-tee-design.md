# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've been running a print-on-demand shop for three years. The first two were pure grind—sketching concepts, hiring freelancers on Fiverr, waiting weeks for revisions, then watching designs sit with zero sales. Last year I built a small agent workflow that cut my concept-to-listing time from six days to four hours. Here's the exact system.

## The Agent Stack

**Agent 1: Trend Scout**  
Runs every Monday at 6 AM via a cron job on Railway. It scrapes the top 500 bestsellers in my niche (retro gaming, developer humor, plant parenthood) from Merch Informer and Etsy's public API. Outputs a JSON file: `{"phrase": "rubber duck debugging", "monthly_searches": 2,400, "competition_score": 34, "avg_price": 22.99}`. I keep phrases above 1,500 searches and below 50 competition.

**Agent 2: Concept Generator**  
Takes the top 10 phrases and feeds them to GPT-4o with a system prompt I refined over 40 iterations. Key constraint: "Design for a 12×16 inch print area at 300 DPI. Max 4 colors. No gradients. Vector-friendly shapes only." It returns 30 SVG-ready concepts per phrase—roughly 300 total.

**Agent 3: Visual Critic**  
A fine-tuned CLIP model (trained on 50k successful vs. failed POD designs) scores each SVG on: readability at 2-inch width (mobile thumbnail), color contrast ratio, and "meme clarity"—does the joke land in 0.8 seconds? Keeps top 12%.

**Agent 4: Mockup & Listing Writer**  
Places winners on Placeit templates (I use the "unisex tee flat lay" and "lifestyle coffee shop" mockups exclusively—tested 14 templates, these two convert 3.2× better). Writes titles, bullets, and 13 tags per listing using Merch Informer's keyword API. Pushes to Printful via API.

## Numbers That Matter

- **Cost per design**: $0.18 (API calls + Placeit credits)
- **Listings per week**: 35–40
- **Conversion rate**: 2.1% (shop average before agents: 0.7%)
- **Time invested**: 45 minutes Monday (review/approve), 20 minutes Wednesday (check rejected concepts for patterns)

## The Honest Trade-off

The agent pipeline produces *competent* designs consistently, but it rarely produces *breakout* designs—the ones that hit 500+ sales in a month. My three best sellers ever (combined $18K profit) came from hand-drawn concepts the agents would've scored low on "meme clarity" because they were weird, specific, and slightly ugly. I still spend Sunday afternoons sketching in Procreate for that reason. The agents fund the shop; the weird human ideas fund the mortgage.

## If You Want to Replicate This

1. Start with just Agent 1 + 2. Use Zapier to pull Merch Informer CSV → GPT → Google Sheets. No code required.
2. Set a hard rule: **never approve a design you wouldn't wear yourself**. The agents will give you 300 options. 290 are garbage. Your taste is the final filter.
3. Track "cost per winning design" (total API spend ÷ designs that hit 50+ sales). My target is under $12. Yours will differ by niche.

The agents don't replace creativity. They replace the blank page. That's the only part I was bad at anyway.

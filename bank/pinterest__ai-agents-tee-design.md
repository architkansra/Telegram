# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I spent three months last year designing shirts manually in Illustrator. Twelve designs. Two sold. Then I switched to an AI-agent workflow and produced 40 designs in a weekend, 14 of which cleared 50 sales each. The difference wasn't the art tool. It was the agent.

Here's the workflow I use now, with the exact tools and numbers.

## The Stack

- **Midjourney v6** for base imagery (I pay for the $30/month plan, 15 fast GPU hours is plenty)
- **Claude or GPT-4o** as the agent for prompt engineering, naming, and listing copy
- **Canva Pro** for layout, mockups, and print-ready exports
- **Printify** for POD fulfillment (I test on the $9/mo plan)
- **A simple Notion board** to track which prompts produced winners

Total monthly cost at my volume: about $65. Break-even is one sold shirt per month.

## Step 1: Niche Research Before Any Prompt

I never start with "design a cool shirt." I start with a niche where buyers already spend. My agent gets this brief:

> "I sell graphic tees on Etsy. Give me 10 micro-niches with buying intent, where competition is low enough that a new listing can rank. Include search volume estimate and one emotional trigger per niche."

I pick three niches per batch. Last batch: "introverted nurses who drink tea," "retired engineers who fish," and "dog moms who camp." Specific beats broad every time.

## Step 2: Prompt Generation With Constraints

This is where the agent earns its keep. I don't write image prompts myself anymore. I feed the niche and constraints:

> "Generate 8 Midjourney prompts for [niche]. Each prompt must: use a single central subject, work as a 14x16 inch print, avoid text, avoid faces, use a 2-color palette maximum, and be readable at 300 DPI on a black tee."

The constraint list matters. Without it I got beautiful art that printed muddy. I also require "vector-like clean edges" in every prompt because Midjourney defaults to painterly texture that looks soft on fabric.

## Step 3: Generation and the First Filter

I run all 8 prompts, get 4 variations each = 32 images. I cull hard. My rule: if I wouldn't wear it, it dies. That usually leaves 6-9 images. Then I check three things before moving forward:

1. **Contrast test** — screenshot the image, desaturate it. If the subject disappears, kill it.
2. **Scale test** — paste at actual print size. Tiny details that looked great at thumbnail size turn to noise on a shirt.
3. **Color count** — more than 4 colors gets simplified in Canva. Printify's cost structure punishes complexity.

## Step 4: Layout and Mockup

I drop the survivor images into Canva. I use the same 3 mockup templates every time: front-center on black tee, front-center on heather grey, and a lifestyle shot. I change only the design. Consistency in mockup style builds brand recognition across listings.

I add text last, and only when the niche calls for it. "Introverted nurse, please do not make small talk" works. Generic "Live Laugh Love" does not. The agent writes 5 text options per niche; I pick one or none.

## Step 5: Listings That Rank

My agent writes titles and tags using this structure: primary keyword + niche descriptor + use case + material. Example: "Introverted Nurse Tee Shirt, Tea Lover Nursing Gift, Cotton Blend Graphic Top." Fifteen tags, each a phrase people actually type, not single words.

I write descriptions myself in 90 seconds each. The agent drafts them but I rewrite the first line because that's what shows in search results and it needs to sound like a person.

## Step 6: The Test-and-Kill Cycle

I publish 8-12 new designs per week. After 30 days, anything with zero sales gets delisted. Anything with 1-3 sales gets a tag refresh and another 30 days. Anything over 5 sales gets a second colorway and a matching mug listing.

The honest limitation: this system is great at producing competent, sellable designs but it rarely produces a hero product. My best seller last year was still a hand-drawn sketch I refined in Procreate. The agent workflow gives me volume and a steady baseline; the breakout designs still come from me sitting with a stylus for an afternoon. If you want a catalog business, this works. If you want one iconic design, you still need to draw.

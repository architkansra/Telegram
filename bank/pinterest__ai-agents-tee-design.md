# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand shop, and for the first two years I designed every shirt by hand in Illustrator. Then I started experimenting with AI agents to handle the repetitive parts of the workflow — prompt generation, variation testing, and listing copy. The agents did not replace my eye; they removed the boring 80% so I could spend time on the 20% that sells.

Here is the exact system I use now, with real numbers and the one trade-off I had to accept.

## The Setup

My stack is deliberately boring and cheap:

- **Midjourney v6** for base artwork ($30/month)
- **ChatGPT (GPT-4)** acting as a briefing agent that writes 20 prompt variations from one concept
- **Photoshop with the Generative Fill** step for cleanup and upscaling
- **Printify** connected to my Shopify store
- **A Google Sheet** that tracks every design's click-through rate and profit per sale

Total monthly tool cost: about $65. I spend roughly 4 hours per week in this system.

## The Workflow

**1. Concept input (5 minutes)**

I feed the agent a raw idea, usually from a niche I already know sells. Example: "Funny shirts for dog trainers who hate retractable leashes." That's it. No mood board. The agent gets context about my audience (dog owners, 30-55, sarcastic humor) and my price point ($24.99 tee).

**2. Prompt generation (2 minutes)**

The agent outputs 20 distinct Midjourney prompts, each with a different composition: typographic, illustration-led, minimal, vintage, etc. I delete 12 immediately. The remaining 8 go into Midjourney with `--ar 1:1 --v 6.0 --style raw`.

**3. Generation and curation (45 minutes)**

I generate 4 variations per prompt, so 32 images total. I pick the 6 strongest. This is the only step that genuinely requires taste. The agent cannot tell you which design will sell; it can only give you a wider net to cast.

**4. Upscale and cleanup (30 minutes per design)**

I upscale winners with Midjourney's `--upbeta` and move to Photoshop. I remove backgrounds, fix text (AI text is still garbage, so I retype every word in a licensed font), and convert to 300 DPI at 15 inches wide. Printify's mockup generator handles the rest.

**5. Listing copy (10 minutes)**

The same agent writes my title, description, and 13 tags per design. I edit about 30% of what it produces — it overuses words like "unique" and "perfect" and I strip those out.

## The Numbers

After 90 days running this system:

- Designs published: 114
- Designs with at least one sale: 31 (27% hit rate)
- Top seller: 89 units in 6 weeks
- Average profit per sold tee: $9.40
- Total profit: $2,180 net after tool costs

For comparison, my hand-designed pace was 12 designs per month with a 19% hit rate. The agent system let me test nearly 4x more concepts without hiring help.

## The One Trade-off I Had to Accept

The designs look slightly "samey." Because the agent optimizes toward proven patterns (bold text, high-contrast colors, centered composition), my catalog started to look uniform. My brand voice flattened. I solved this by reserving one day per month for entirely hand-drawn concepts — no AI involved — and those hand-made shirts actually carry my highest margins because they feel distinct on the listing page.

## What I Would Not Do

- Do not let the agent pick your niche. It will suggest whatever was trending in its training data, which is already saturated.
- Do not skip the Photoshop cleanup. Raw AI output on a shirt looks cheap and generates returns.
- Do not publish without ordering one physical sample. Colors shift between screen and fabric more than you expect.

## Closing Thought

AI agents are a throughput tool, not a taste tool. They will never tell you why a design resonates. But if you already have taste and just need to test more ideas faster, this system roughly tripled my revenue without tripled my hours. Start with one niche, run 20 designs through the pipeline above, and read your click-through data before scaling.

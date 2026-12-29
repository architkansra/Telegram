# AI agents tee design

# Designing AI Agent T-Shirts That Actually Sell: My Workflow From Prompt to Print

I've been selling print-on-demand tees for about three years, and the shift from "generic AI art on a shirt" to agent-assisted design changed my margins more than any trend did. The difference isn't the image generator. It's treating the whole process like a small production pipeline where an agent handles the boring parts and I handle the taste.

Here's the exact workflow I run today.

## What I Mean by "Agent" Here

A plain image generator makes a picture. An agent makes decisions in sequence. For tees, I want something that can: (1) research what phrases and imagery are already saturated in a niche, (2) propose angles that aren't, (3) generate the art, (4) prepare a print-ready file, (5) write the listing copy and tags. I wire this together with a simple orchestrator — mine is a Python script around 400 lines that calls an LLM API, an image model, and a background-removal service. Nothing fancy. You could build the same thing in n8n or Make if you don't write code.

## Step 1: Niche Research (The Part Most People Skip)

Before generating anything, I have the agent scrape and cluster. I feed it 200-300 top-selling listings from two marketplaces in a niche like "retro computing humor" or "cyberpunk cat." It extracts recurring text, color palettes, and composition patterns, then returns a JSON file of "avoid" and "opportunity" buckets.

Concrete example: in one niche, the agent flagged that 70% of designs used black tees with white line art, and that nobody was doing warm cream backgrounds with rust-red ink. That single insight is worth more than 50 image generations.

## Step 2: Brief Generation

I give the agent a one-line direction: "tee for backend engineers who hate meetings." It returns three briefs, each with a headline phrase, a visual metaphor, a color pairing, and a target audience sentence. I pick one. I always pick one — never all three. Generating three and printing all three is how you end up with inventory nobody wants.

## Step 3: Image Generation With Constraints

This is where people waste money. I use a single prompt template with fixed constraints:

- Flat vector style, 2-color maximum
- Transparent background, no gradients
- Subject centered, occupies 70% of canvas
- No text in the image (I add text separately in Illustrator)
- Negative prompt: "photorealistic, 3D render, watermark, signature, multiple subjects"

I generate 8 variants per brief at $0.04 each. Cost: roughly $0.32 per concept. I review them on a phone screen at arm's length because that's how a customer will first see the listing thumbnail. If it doesn't read at that size, it's dead.

## Step 4: Print Prep

The agent doesn't do this well yet, so I do it manually. I upscale with a local model, convert to CMYK, check that no ink channel exceeds 280% total coverage, and verify the design sits inside the safe zone (14" x 16" for standard adult tees). I add the phrase text in Illustrator using a font I licensed once — JetBrains Mono for the tech niches, a hand-drawn face for lifestyle ones.

## Step 5: Listing Copy

The agent writes the title, 13 tags, and a 150-word description. I edit about 30% of it. It's good at keyword stuffing naturally and bad at sounding like a human, so I rewrite the first two sentences by hand. That's the hook and it matters.

## The Honest Trade-off

Here's the limitation I keep running into: agents are excellent at pattern-matching what sells and terrible at inventing taste. Every design that's sold well for me has had one decision I made that the agent would never have suggested — the cream background, the odd crop, the phrase that's slightly too long. The agent gets you to a competent baseline fast. It will not get you to a bestseller. You still have to be the editor.

My realistic throughput: about 12 listings per week, 2-3 of which ever make real money. The rest fund themselves and occasionally one pops. That's the honest math.

If you're starting: build the research step first. Skip everything else until the agent can tell you what not to make. That single filter saved me more than the image generator ever did.

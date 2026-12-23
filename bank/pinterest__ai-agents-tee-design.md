# AI agents tee design

# How I Use an AI Agent to Design T-Shirts That Actually Sell

I run a small print-on-demand shop, and for the first two years I designed every shirt by hand in Illustrator. Some weeks I'd spend six hours on a single graphic and sell zero units. Then I started delegating the heavy lifting to an AI agent workflow, and my output went from roughly eight designs a month to about forty. Revenue didn't quadruple, but it roughly doubled, mostly because I could test more ideas faster.

Here's the exact setup I use.

## The Agent Stack

I use a single agent loop with three tools wired together:

- **Text generation** for concept and copy — slogans, taglines, niche phrases.
- **Image generation** for the art — I use Midjourney for illustrated styles and DALL-E 3 for clean vector-friendly graphics.
- **A cleanup script** I wrote in Python using `rembg` and Pillow that strips backgrounds, crops to a 4500×5400 px canvas at 300 DPI, and exports PNG.

The agent's job is to chain these: given a niche, it generates ten concepts, picks the three most distinct, renders each, and runs them through cleanup. I review and upload the survivors.

## My Step-by-Step Workflow

1. **Brief the agent.** I give it a niche plus constraints: "retro camping aesthetic, 4-color palette, no text larger than 3 inches wide." Vague briefs produce generic results.
2. **Generate concepts.** The agent returns ten text descriptions. I usually discard seven immediately — they're either cliché or unprintable.
3. **Render.** Each surviving concept becomes an image prompt. I render four variations per concept.
4. **Cleanup.** The Python script removes backgrounds and pads to print-ready dimensions. This step alone saves me about twenty minutes per design.
5. **Mockup and list.** I drop the PNG into a mockup template in Canva, write a title and tags, and upload.

## Numbers That Matter

- **Cost per design:** about $0.40 in API/image credits.
- **Time per design:** roughly twelve minutes end to end, down from forty-five.
- **Hit rate:** about one in six designs sells at least one unit. That hasn't changed from my hand-drawn days, but I can now test six times as many ideas.
- **Margin:** I price shirts at $22.99 with a $8.50 base cost. The extra volume more than covers the API spend.

## The Honest Limitation

The agent is bad at typography. It will happily render beautiful art with misspelled or awkwardly spaced text, and it doesn't understand safe zones for print — anything within half an inch of the garment edge risks getting cut off during pressing. I now generate all text separately in Illustrator and composite it onto the cleaned art. That's the one step I haven't been able to automate without quality loss, and it's where about a third of my time still goes.

## What I'd Tell Someone Starting Out

Start with one niche, not ten. The agent will tempt you to flood every category at once, and you'll end up with a store full of designs nobody searches for. Pick a niche with proven demand — I use EverBee to check Etsy search volume before committing — and let the agent help you dominate that slice first.

Also, always order a sample. AI-generated art sometimes has artifacts that only show up on fabric. I've caught at least four designs where the cleanup script left faint halos that looked fine on screen and terrible on cotton.

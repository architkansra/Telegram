# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand shop with about 40 live listings, and roughly half of them were designed with the help of AI agents. The ones that convert best aren't the flashiest designs — they're the ones where I let the agent handle the tedious parts and I stayed in charge of taste and niche judgment.

Here's the workflow I've settled on after testing about a dozen approaches.

## The Stack I Actually Use

I keep it simple: ChatGPT for prompt expansion and niche brainstorming, Midjourney for the base artwork, and Canva for the final layout, text placement, and export at 4500x5400px at 300 DPI. That resolution is the minimum most POD platforms require for a front-print t-shirt, and going lower guarantees a blurry mockup.

The "agent" part isn't magic. It's a saved system prompt I reuse that forces the model to behave like a product designer instead of a chatbot. Without it, I got vague answers like "maybe a cat with sunglasses." With it, I get specific direction.

## Step 1: Pick the Niche Before Touching Art

I never start with "design a cool shirt." I start with a niche filter. My rule: the niche needs at least 10,000 monthly searches on Etsy and fewer than 500 competing listings with the exact keyword phrase. If it fails either test, I move on.

My system prompt for the agent includes this instruction:

> "Act as a POD product researcher. Given a broad theme, return 5 micro-niches, each with a sample slogan under 6 words, a target buyer persona in one sentence, and one color palette of 3 hex codes. Do not suggest designs — only concepts."

That one constraint — "do not suggest designs" — saved me hours. The agent would otherwise drift into describing artwork I'd have to ignore anyway.

## Step 2: Generate the Artwork in Batches

Once I have a concept, I move to Midjourney. My prompt template:

```
[subject], [style], [mood], vector-style graphic, flat colors, 
isolated on white background, t-shirt design, no text, 
centered composition --ar 4:5 --v 6 --style raw
```

I run 4 variations per concept and keep maybe 1. The hit rate is low — roughly 1 in 8 generations is usable — so I budget 15 minutes per design, not 5.

The white background matters. If the agent generates art with a colored background, I reject it immediately. Compositing on a white base is 10x faster in Canva than masking out a complex background.

## Step 3: Layout and Text in Canva

This is where the agent concept actually shines for me. I paste the chosen artwork into Canva, set the canvas to 4500x5400px, and use a saved brand kit with my 3 most-used fonts. The agent's earlier output already gave me the slogan, so placement is mechanical: centered, 180px from the bottom, 240pt font size, letter-spacing at +5.

I also generate a mockup here. Canva's built-in mockup feature works, but I prefer exporting the flat design and dropping it into Printful's mockup generator because the fabric texture looks more realistic.

## Step 4: Listing Copy

The same agent that brainstormed the concept also writes my Etsy listing. I feed it the final design description and ask for a title under 140 characters, 5 tags, and a 150-word description. I edit maybe 30% of it — the agent overuses words like "perfect" and "unique" — but it's a solid first draft.

## The Honest Limitation

AI-generated artwork still struggles with hands, text within images, and anything requiring exact symmetry. I had a design with a wolf howling at a moon, and the moon looked like a potato. I spent 20 minutes in Photoshop fixing it, which erased any time savings from using AI in the first place.

My fix: I now avoid subjects where anatomical accuracy matters. Geometric patterns, bold typography, and abstract nature scenes have the highest success rate. If the design needs a detailed animal face, I either hire a freelancer on Fiverr for $15 or accept a more stylized, flat-art look.

## What I'd Tell Someone Starting Today

Don't buy a course. Pick one niche, run 10 designs through this pipeline, list them, and wait 30 days. The data from those 10 listings will teach you more than any tutorial. My first 10 designs sold zero units. My next 10, after adjusting based on search-term data, sold 23 units in the first month. The agent didn't get smarter — I got better at feeding it better inputs.

The AI is a tool. The taste is still yours.

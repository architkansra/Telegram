# AI agents tee design

# How I Use AI Agents to Design Print-on-Demand Tees That Actually Sell

I sell graphic tees on two print-on-demand platforms, and for the last several months I've been running a small fleet of AI agents to handle the design pipeline. Not the final artistic decisions — those stay mine — but the repetitive scaffolding that used to eat about twelve hours a week: niche research, prompt drafting, mockup generation, and listing copy. Here's the exact workflow I landed on after burning through three failed iterations.

## The agent stack

My setup uses four agents, each with a single job:

1. **Research agent** — pulls search-volume and competition data from Etsy and Amazon Merch using a scraping script I wrote in Python. It outputs a CSV of 30–50 keyword phrases ranked by a simple ratio: monthly search volume divided by the number of competing listings. I keep anything above a 1.5 ratio.

2. **Prompt agent** — takes the top 10 keywords from that CSV and generates 3–4 image-generation prompts per keyword, each targeting a different visual style (minimalist line art, vintage badge, bold typography, illustration). I use GPT-4 with a system prompt that constrains it to specific art-direction vocabulary so outputs stay consistent.

3. **Generation agent** — feeds those prompts into Midjourney (v6) and DALL-E 3 in parallel, producing 6–8 variations per prompt. It also handles upscaling and background removal via a Replicate API call to remove.bg's model.

4. **Listing agent** — writes titles, tags, and descriptions in a format pre-mapped to both platforms' character limits and tag counts.

## The workflow, step by step

**Monday: research batch.** I run the research agent once. It takes about four minutes and hands me a ranked list. I manually review the top 10 and cut anything that feels too niche or too saturated. Usually I keep 6–8.

**Tuesday: prompt and generate.** The prompt agent produces 24–32 prompts. I review them, delete maybe a third that are off-brand or too complex for tee printing, and run the remainder through generation. That yields roughly 100 raw images.

**Wednesday: curation day.** This is the step I will not automate. I look at every single image at 100% zoom on my second monitor, checking for anatomical errors, unreadable text, and artifacts near the edges. I keep 15–20 designs. The rest go into an archive folder in case I want to revisit them later.

**Thursday: mockups and listings.** The listing agent drafts copy. I paste designs into my mockup templates in Photoshop (I have 12 templates set up with smart objects — drop in the design, export, done). Then I upload to both platforms.

## What I got wrong the first two times

**Iteration one:** I let the generation agent auto-select the best image from each prompt based on a CLIP similarity score. Disaster. The scores favored visually complex, colorful designs that looked great as thumbnails but printed terribly on tees — too many colors, too much fine detail lost in the ink transfer. I now curate by hand.

**Iteration two:** I had the prompt agent write in natural language ("a cool t-shirt design about cats"). Results were generic and duplicated across competitors. The fix was locking the prompt template to a strict format: subject, style modifier, color palette, negative space instruction, and a line-weight directive ("clean 2px stroke, no gradients"). That single change cut my rejection rate during curation from about 60% to 25%.

## The limitation I still live with

The biggest unsolved problem is font rendering inside AI-generated images. Midjourney and DALL-E both produce gorgeous lettering that falls apart when you zoom in — kerning is uneven, individual glyphs warp, and certain combinations of letters morph into each other. For any design that relies on text, I generate the illustration only, then set the type myself in Illustrator using a licensed font. This adds 10–15 minutes per design and breaks the fully automated pipeline. I've tried several text-specific models and none are reliable enough to skip the manual step. If a design is 70% typography, I usually just build it from scratch rather than generating it.

## Numbers from the last full month

- Designs published: 47
- Designs that sold at least one unit: 19
- Best performer: a vintage-style line-art design of a French bulldog in a space helmet, sold 34 units across both platforms
- Time spent per published design: roughly 35 minutes (down from about 90 before the agent pipeline)

The 40% sell-through rate is modest, but it's double what I had when I was designing everything manually and guessing at niches. The real gain isn't the designs themselves — it's that I can test more of them faster, which is what actually moves revenue in print-on-demand.

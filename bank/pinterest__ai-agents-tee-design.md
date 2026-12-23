# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I run a small print-on-demand shop, and for the first two years I designed every shirt by hand in Illustrator. Some weeks I'd ship two designs. Other weeks, none. The bottleneck was never the printing — it was the idea-to-file pipeline. AI agents changed that for me, but not in the "press a button, get a bestseller" way the tutorials promise. Here's the workflow I actually use, what it costs, and where it still bites me.

## What I Mean by "AI Agents" Here

I'm not talking about one chatbot prompt. An agent, in my setup, is a chain of small automated steps that hands work from one tool to the next. I built mine in Make.com wired to OpenAI's API, with a few n8n branches for image work. Total monthly cost: about $38 in API calls and credits. The chain does four things: research, ideation, generation, and prep.

## Step 1: Research Agent — Finding Angles, Not Trends

My research agent runs nightly. It scrapes Etsy search results for a niche keyword (I rotate "dog mom," "nurse humor," "plant lover," etc. weekly), pulls the top 20 listings, and summarizes common phrases, color palettes, and what's *missing* — angles competitors aren't covering. I feed it a prompt that ends with: "List five underserved angles under 8 words each."

This matters because agents are terrible at originality but great at gap-finding. Last month it flagged that every "plant lover" shirt said "plant mom" — almost none said "plant dad." I made six "plant dad" designs. Three sold within a week.

## Step 2: Ideation Agent — Briefs, Not Full Designs

The research output feeds a second agent that writes design briefs: subject, style (line art, retro, minimalist), 3 color palettes as hex codes, and a short prompt I can paste into an image generator. I never let this agent write final copy. It hallucinates fonts I don't own and suggests copyrighted characters constantly. I treat its output like a junior designer's first sketch — useful scaffolding, never final.

## Step 3: Generation — Ideogram for Text, Midjourney for Imagery

This is where I split tools, and it's the single biggest quality lever I've found:

- **Ideogram** for anything with text. It's the only generator I've tested that reliably renders short phrases legibly on shirts. I set aspect ratio 1:1, style "typography," and run 4 variants.
- **Midjourney** for image-heavy designs. I use `--no text` in every prompt because Midjourney's typography is still unusable for print.

Cost: roughly $0.08 per Ideogram generation, $0.04 per Midjourney fast-mode run. A batch of 12 designs costs me about $1.40 total.

## Step 4: Prep Agent — Upscale, Mockup, List

My last agent takes approved images and: upscales to 4500×5400px (Printful's minimum for a 15" print), generates 4 mockups on blank tees using a Canva API template, drafts an Etsy title and 13 tags, and drops everything in a Google Drive folder named by niche. I spend about 4 minutes per design reviewing before publishing. Review time is the one step I refuse to automate — agents miss trademarked phrases and misspelled words roughly 1 in 8 times.

## The Honest Limitation

Here's the trade-off nobody mentions: agents compress your *throughput* but not your *taste*. My shop went from 2 designs a week to 15, and revenue followed. But the designs that actually sell long-term — the ones customers photograph and post — are still the ones where I sat with the image for ten minutes and adjusted the kerning, shifted the design up 2 inches, or killed a color that looked muddy on a dark tee. Agents get you to "good enough" fast. "Good enough" sells once. "Considered" sells for years. I now budget one hour per week where I do nothing but manually refine agent outputs, and that hour out-earns the other five.

## Numbers From My Last 90 Days

- Designs generated: 180
- Designs published: 62 (about one-third pass my quality bar)
- Designs that sold at least once: 31
- Top seller: a "plant dad" typographic design, 47 units
- Total ad spend: $0
- Agent + tool cost: ~$114

## If You're Starting Today

Don't build the full pipeline first. Start with one agent — the research one — and run it manually for two weeks. You'll learn what your niche's gaps actually are before you spend money generating images for the wrong angles. Then add generation. Then add prep. The order matters because each step's output quality depends on understanding the previous one.

One last thing: never publish an agent-generated design without reading every word on it out loud. I skipped this once. The shirt said "World's Okayest Dog Father." It sold 11 units before a customer photo made me realize the "F" looked like an "E." I refunded every order. The agent

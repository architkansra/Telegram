# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've been running a print-on-demand shop for years, and somewhere along the line I stopped designing every tee by hand and started building AI agent workflows that handle everything from concept to mockup. Here's exactly how it works, what tools I use, and where the process still falls short.

## The Core Idea

Instead of opening one tool and staring at a blank canvas, I chain multiple AI agents together — each handling a specific job — so that a single prompt can produce a publishable, niche-targeted t-shirt design in under fifteen minutes. The agents don't replace my taste. They replace my bottleneck.

## The Agent Stack

I run four agents in sequence. Each one takes the output of the previous agent as its input.

**Agent 1: Niche Research & Hook Generation**

This agent pulls keyword data and audience pain points from my product research spreadsheet (a Google Sheet I update manually). I feed it a broad category — say, "outdoor hobbies" — and it returns ten specific audience micro-niches with a one-sentence hook for each. Example output: *"Hikers who carry too much gear — the 'heavy pack, light jokes' crowd."*

I use Claude for this step because it handles structured prompts well and doesn't hallucinate market data when I supply the source data myself.

**Agent 2: Design Concept Writer**

This agent takes the winning hook and produces three design concepts. Each concept includes:

- A visual description (style, layout, color palette)
- The exact text to place on the shirt (headline + subtext, max 8 words combined)
- A target aesthetic reference (e.g., "70s national park poster" or "minimalist line-art")

I run this through GPT-4 with a system prompt that forces it to avoid cliché phrases like "life is good" or "explore everything." If the output uses any of my banned phrases (a list I maintain), the agent regenerates.

**Agent 3: Image Generation Prompt Builder**

This is the agent most people skip, and it's the one that matters most. Rather than typing a prompt into Midjourney or DALL·E directly, I have an agent that converts the design concept into a polished generation prompt with specific parameters — aspect ratio, style tokens, negative prompts, and composition instructions.

My prompt template looks like this:

```
[subject description], [art style], [color constraint], 
flat vector illustration, white background, 
no gradients, no photorealism, centered composition, 
suitable for screen printing --ar 4:5 --no photographic, blurry, text
```

The agent fills in the bracketed sections based on the concept. I generate in Midjourney v6.1 and pick the strongest of four outputs.

**Agent 4: Mockup Assembler**

Once I have a clean PNG design, this agent places it on a t-shirt mockup template using a script I wrote that calls the Placeit API. It generates front-view and back-view mockups, adds the product title and bullet points to my listing draft, and outputs everything into a folder ready for upload to Merch by Amazon or Etsy.

## The Numbers

Before automation, I could produce about 3 designs per day with quality output. With this agent pipeline, I produce 15–20 per day. I still review each one — I'm not publishing blindly — but the review takes me 90 seconds per design instead of 20 minutes of creation time.

My acceptance rate is roughly 40%. That means from 20 generated designs, about 8 go live. Six of those 8 typically earn under $2/month. One or two gain traction. That's normal for POD.

## Where It Still Fails

Text rendering. No image generation tool I've tested places readable, well-kerned text on a shirt reliably enough to use directly. Every design still gets its text added in Canva or Illustrator after the AI generates the illustration layer. This is the single biggest time cost remaining — about 3–4 minutes per approved design just to handle typography.

I've tried having the image generator include text in the prompt. It never works cleanly. Letters merge, spacing goes wrong, or the model invents extra words. The workaround is to prompt with `no text` and add type separately. It's not elegant, but it's reliable.

## My Setup for Replicating This

- **Orchestration:** I run the agents through a simple Python script using the Anthropic and OpenAI APIs. Each agent is a function call with a fixed system prompt and the previous output injected as context.
- **Image generation:** Midjourney via Discord (I batch my prompts Sunday nights to manage queue time).
- **Mockups:** Placeit API at $15/month for the premium tier.
- **Listing copy:** A separate lightweight agent (GPT-4o-mini) that writes titles and bullet points from the design concept — costs me fractions of a cent per listing.

Total monthly tool cost: around $65–80 depending on Midjourney usage.

## What I'd Tell Someone Starting Out

Don't try to build all four agents at once. Start with the concept writer. Get good at prompting it so that the hooks and design briefs are genuinely specific and niche — not generic "live laugh love" garbage. Once your concept output is strong, everything downstream gets easier because the image prompts and listings inherit that specificity.

The agents handle volume and consistency. You handle taste and final judgment. That division is the whole point.

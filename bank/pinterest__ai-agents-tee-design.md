# AI agents tee design

# The Low-Maintenance Tee System: How to Run an AI Agent-Driven Design Workflow That Sells

I spent years staring at blank Photoshop canvases, trying to force trends that died before I finished the first draft. About 18 months ago, I built an AI agent workflow that now generates roughly 12 to 18 sellable designs per week with about 90 minutes of my time total. This isn't magic; it's a specific process I use to bridge the gap between automated generation and actual market demand.

## The Setup: What I Use

I run everything through a combination of three tools that talk to each other via API:

*   **ChatGPT (4o or Claude Sonnet 3.5)** for the heavy lifting—concept generation and code output.
*   **Midjourney** for the initial image assets (I use the `--v 6.0` model for better text handling and texture).
*   **Canva** (the free version is fine) for the final assembly and export.

I don't use expensive design software. I use tools that have a low learning curve so the automation stays sustainable.

## The Workflow: Step by Step

### 1. The Niche Brainstorm
I start with a list of evergreen categories: hobbies, personality traits, retro aesthetics, and "dad joke" styles. I avoid anything date-specific. My current rotation includes:
*   "Mildly Inconvenient Facts"
*   Vintage travel destinations
*   Personality archetypes (e.g., "I'm not arguing, I'm just explaining why I'm right")

I keep a running text file of about 50 prompts. I never write these from scratch each time; I edit the file.

### 2. The Prompt Structure
I feed a structured prompt to the AI. Here is a template I use, slightly modified for each run:

> "Act as a textile designer. Create a single, square, vector-style illustration for a t-shirt. The theme is [INSERT THEME]. The style is minimal line art with flat color blocking. No shading. The design should be centered, suitable for a 12x12 inch print area. Output the description in this exact format: [IMAGE PROMPT] | [HEX CODE 1] | [HEX CODE 2] | [HEX CODE 3]. Do not include any text or slogans in the image itself."

I run this prompt three times per session to get three distinct directions.

### 3. Image Generation
I take the `[IMAGE PROMPT]` output and put it into Midjourney. I use the `/blend` command occasionally if I like elements from two different runs, but usually, I just upscale the one I like best.

**The trade-off:** AI-generated art can sometimes have wonky proportions or text that looks like gibberish. I accept that I will have to clean up about 20% of the outputs in Canva. I don't fight it; I just budget that 20% into my time expectation.

### 4. Assembly in Canva
Once I have the PNG or SVG from Midjourney, I drop it into a Canva template. I have a set of about five templates saved: one for a centered graphic, one for a pocket placement, one for an all-over repeat, etc.

I add a simple tagline if the design calls for it, using a font like "Montserrat" or "Nunito." I keep the typography sans-serif and large. Readability on a t-shirt is non-negotiable.

### 5. Export and Upload
I export the final design as a high-quality PNG with a transparent background. Then I upload it to my print-on-demand account (I use Printful integrated with Etsy). I write the tags and description last, using keywords that describe the *visual* rather than the trend. For example: "minimalist line art cat," "vintage travel map illustration," "simple geometric face."

## The Numbers Game

This system works because I treat it like a numbers game, not an art competition.

*   **Time investment:** 90 minutes per week. That's roughly 15 minutes a day, or one longer session on a weekend.
*   **Output:** Roughly 12–18 finished, upload-ready designs per week.
*   **Sell-through rate:** This varies by niche, but I've found that evergreen styles (simple line art, wordplay, retro maps) have a longer shelf life than "trendy" styles that peak and vanish in two weeks.

I don't expect every design to be a bestseller. I expect the volume to even out the odds. If I upload 520 designs in a year, and 50 of them take off, that's a meaningful side income without me burning out.

## One Honest Limitation

The system requires a tolerance for "good enough." The AI will not produce museum-quality art. It will produce serviceable, sellable graphics. If you are a trained designer looking to automate your high-end portfolio, this workflow will likely frustrate you. It is built for the market demand of simple, graphic tees, not fine art.

I check my shop once a month to see what's selling and adjust the prompt file accordingly. Maybe I notice "travel maps" are getting more clicks than "personality archetypes," so I shift the prompt ratio. That's the only active management the system requires.

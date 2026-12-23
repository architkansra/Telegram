# AI agents tee design

# Designing T-Shirts With AI Agents: My Repeatable Workflow

I design and sell print-on-demand tees, and about half my catalog now starts with an AI agent rather than a blank canvas. The agent does not replace my taste; it compresses the boring parts. Here is the exact pipeline I run from idea to a print-ready file, plus the one place it still bites me.

## What "AI agent" means in this context

I am not talking about a chatbot that spits out one image. I use an agent setup that chains three jobs: research, generation, and cleanup. First it scans a niche (say, "retro hiking club") and proposes 10 concepts with short copy. Then it generates 4-6 image variations per concept. Then it flags which ones have clean negative space, readable text, and no obvious copyrighted logos. That triage alone saves me roughly 6-8 hours per collection.

If your agent cannot do multi-step reasoning, you can fake it with three separate prompts saved as templates. The key is keeping the steps explicit so you can rerun them.

## My tool stack

- **Image generation:** Midjourney for texture and style, DALL-E 3 when I need legible text in the design.
- **Vector cleanup:** Vectorizer.ai or Adobe Illustrator's Image Trace. I never ship a raster file to a printer.
- **Upscaling:** Topaz Gigapixel or a free 4x upscaler. Target 300 DPI at 15x15 inches minimum.
- **Mockups:** Placeit or a Photoshop action set I bought years ago.
- **Agent orchestration:** A simple agent builder (I use one that chains LLM calls with a small Python script). Nothing fancy.

## The workflow, step by step

**1. Niche + angle.** I give the agent a niche and a constraint. Example: "Retro hiking club tees, 1970s national-park poster style, no text longer than 4 words." Constraints are what make outputs usable.

**2. Concept list.** I ask for 12 concepts, each with a headline, a visual description, and a target buyer. I discard 8 immediately. The agent is good at volume, bad at filtering for taste.

**3. Generate.** 4 images per surviving concept. I use `--stylize 250` and `--chaos 15` in Midjourney as a starting point, then tighten. For text-heavy designs I switch to DALL-E 3 because Midjourney still mangles longer words.

**4. Triage.** I check each image against three rules: (a) is the focal element centered and readable at thumbnail size? (b) is there at least 2 inches of clear space around it for print margins? (c) does it contain anything that looks like a real brand or character? Fail any rule, regenerate.

**5. Vectorize and clean.** I trace in Illustrator, reduce colors to a maximum of 6-8 for screen printing (or keep full color for DTG), and fix broken paths. This step takes 10-20 minutes per design and is where most of my actual skill goes.

**6. Upscale and export.** Final PNG at 300 DPI, transparent background, sRGB. I also export the vector as an SVG backup.

**7. Mockup and list.** Three mockups (front flat, lifestyle, folded). Title, 13 tags, description with sizing. I batch 20 listings in one afternoon.

## Pricing and margins

My tees retail between $24 and $32. Print cost runs $8-12 depending on method. After platform fees I net roughly $9-13 per shirt. The agent workflow does not raise my price; it raises my throughput. I went from 4 new designs a month to about 25, which is where the money is.

## The honest limitation

Text. AI agents still cannot reliably produce correct, stylized, multi-word text on a design. "Hiking Club" comes back as "Hikng Clb" half the time, and even when it is right, the kerning is dead. I now generate the graphic without text, then add typography myself in Illustrator. If you need lettering-heavy tees, budget extra manual time or use a separate text-focused model. This is the single biggest gap between "looks cool on screen" and "ships to a customer."

## If you are starting today-ish

Start with 5 designs, not 50. Run them through a real printer or a test order. Fix the one that fails. Then scale. The agent gives you volume for free; discipline is what keeps you from printing 40 shirts nobody wants.

# AI agents tee design

# How I Design T-Shirts With AI Agents (And Where It Still Falls Short)

I've sold 347 shirts through Printful and Redbubble since I started treating AI agents as design partners instead of magic wands. The difference between "cute graphic" and "consistent seller" comes down to how you structure the workflow.

## The Agent Stack I Actually Use

**Midjourney v6** for concept generation — specifically the `--style raw --stylize 250` flags to keep output print-ready instead of artsy. **ChatGPT-4o** for prompt engineering and copy variations. **Vectorizer.ai** for upscaling to 4500×5400px at 300 DPI. **Figma** for final composition and placement testing on mockups.

I run three agents in sequence, not parallel. Each has a single job.

## The Three-Agent Workflow

**Agent 1: Concept Developer (ChatGPT)**
```
You're a merch designer targeting [niche: e.g., "vintage motorcycle enthusiasts"]. 
Generate 10 design concepts that work as 12×16" chest prints. 
Each concept: one sentence visual description + 3 keyword tags for Midjourney. 
Avoid: gradients, fine lines under 2pt, copyrighted IP, text-heavy layouts.
```
I get back structured concepts like "Distressed 1970s Honda CB750 side profile, halftone texture, muted rust/orange palette — tags: vintage motorcycle, halftone, distressed texture."

**Agent 2: Visual Generator (Midjourney)**
I feed each concept through with a locked prompt template:
```
/imagine [concept description] --ar 2:3 --style raw --stylize 250 --no text, watermark, signature, border, frame, mockup, model, background --quality 2
```
The `--no` list saves me hours of cleanup. I generate 4 variations per concept, download the cleanest one.

**Agent 3: Production Prep (ChatGPT + Vectorizer + Figma)**
ChatGPT writes 5 title/tag/description sets per design, optimized for each platform's character limits. Vectorizer.ai handles the upscale — I batch 20 at a time, costs $0.10/image. Figma gets the final 4500×5400px transparent PNG placed on a 12×16" artboard with safe-zone guides.

## Numbers That Matter

- **4500×5400px minimum** for Printful all-over prints; 3600×3600px works for standard chest prints
- **12 concepts → 48 generations → 12 final designs** per session (2 hours total)
- **$2.40** Vectorizer cost per batch of 12
- **~15% sell-through** on designs that pass my "would I wear this" filter vs ~3% on pure AI experiments

## The Honest Limitation

AI agents cannot reliably handle **text integration**. Every design with a slogan, quote, or brand name requires manual typesetting in Figma — kerning, hierarchy, fallback fonts for licensing. I've tried prompting "clean typography" a hundred ways. It still hallucinates letterforms. Budget 15 minutes per design for this step, or your listings look amateur.

## One Rule I Never Break

If I can't explain the design concept in one sentence to a stranger at a bar, I don't list it. The algorithm rewards clarity. So do buyers.

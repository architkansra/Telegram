# AI agents tee design

# How I Design T-Shirts With AI Agents Without Losing the Human Touch

I run a small print-on-demand shop, and about a year ago I started delegating the grunt work of t-shirt design to AI agents. Not the creative decisions. The grunt work. There's a big difference, and getting that boundary right is what separates a catalog of generic slop from shirts people actually wear.

Here's my setup and the lessons I've learned.

## The Stack I Actually Use

My pipeline has three agents, each with one job:

1. **Concept agent** — takes a theme word (e.g., "retro space") and returns 10 design briefs: subject, mood, color palette, and target audience. I use a structured prompt with a JSON schema so outputs are parseable, not prose.
2. **Image agent** — receives one brief at a time and generates a 2048x2048 PNG. I cap it at 4 variations per brief.
3. **Critique agent** — scores each image on 5 criteria: printability, silhouette clarity, color count, trend fit, and emotional hook. Score below 7/10 gets discarded.

Total cost per final design: roughly $0.40 in API calls. Time: about 8 minutes of my attention per shirt, mostly reviewing the critique agent's notes.

## The Workflow Step by Step

**Step 1: Brief generation.** I feed the concept agent a single theme plus a constraint like "no text, must read at 3 feet." Text on shirts is a trap — it limits the print placement and ages poorly. I learned that the hard way after 40 unsold inventory pieces.

**Step 2: Batch generation.** Four images per brief. I don't generate 20 at once because the image agent loses coherence past 6 sequential calls in a session. Quality degrades. Batch size of 4 keeps it sharp.

**Step 3: Automated critique.** The critique agent rejects anything with more than 6 colors (screen printing cost), low contrast, or ambiguous focal point. This single step cut my revision rate from 60% to about 15%.

**Step 4: Human review.** I review survivors on a physical mockup at actual print size. Screens lie. A design that looks bold on a 27-inch monitor often looks timid on a chest.

**Step 5: Typography layer (optional).** If the brief calls for text, I add it in Affinity Designer, never in the image agent. AI lettering is still unreliable for clean kerning.

## What I Actually Sell

Three categories perform consistently:

- **Niche hobby shirts** (birdwatching, homebrewing, specific dog breeds) — 12-18% conversion on Pinterest traffic
- **Minimalist line art** — cheapest to print, highest margin
- **Retro typography combos** — but only when I hand-place the type

Generic "cool aesthetic" designs tank. The agents are great at executing a specific brief; they're terrible at knowing what a community actually cares about. That's my job.

## The Honest Limitation

Here's the trade-off I can't engineer around: AI agents optimize for visual impressiveness, not wearability. They will happily generate a shirt that looks stunning on screen but feels like wearing a billboard. I've had agents produce gorgeous 12-color designs that cost $28 to screen print and sell for $22. The critique agent's color-count rule catches most of this, but taste — knowing whether a design feels like a shirt versus a poster — still requires a human eye. I catch maybe 3 out of 4 bad calls. That last 25% is where my margins live, and where I still do the thinking myself.

## One Rule I Never Break

Never let the agents pick the blank. Fabric weight, fit, and color of the shirt determine whether a design works. I order samples of 3 blanks per season and design against those specifically. An agent doesn't know what a 6.1 oz cotton crew neck looks like in heather gray versus solid black. That part is mine.

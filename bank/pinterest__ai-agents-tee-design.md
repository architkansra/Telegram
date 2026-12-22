# AI agents tee design

# Designing T-Shirts Around AI Agents: A Practical Workflow

I sell print-on-demand shirts on three platforms, and the niche that's quietly outperformed my others is AI agent-themed apparel. Not "AI robot" generic art — designs that nod to actual agent behaviors: tool calls, loops, memory, handoffs, retries. Buyers in this niche are developers, MLOps folks, and tech-curious gift shoppers who recognize the references. That recognition is what makes them buy.

Here's the workflow I've settled on after roughly 18 months and about 240 live listings.

## Step 1: Pick one agent behavior per design

The mistake I made early was mashing every AI concept onto one shirt. "AI AGENT POWERED BY GPT-4 WITH RAG AND TOOLS" reads like a spec sheet, not apparel. One behavior per design.

Concepts that have converted for me:

- **The loop** — "Observe. Think. Act. Repeat." with a circular arrow motif
- **The tool belt** — a little agent figure with icons for search, code, browser, calendar
- **Handoff** — two agent avatars passing a baton labeled "context"
- **Retry logic** — "Attempt 7 of 12" with a progress bar
- **Memory** — a filing cabinet or sticky-note cluster labeled "short-term" and "long-term"
- **Guardrails** — a bowling-lane bumper or fence motif with "bounded autonomy"

Each design gets a single hero concept. Subtle secondary text is fine; a second hero concept kills it.

## Step 2: Write the prompt for the art, not the whole shirt

I generate base art in Midjourney v6 and refine in Photoshop. The prompt discipline matters more than the tool.

Template I reuse:

> minimalist vector illustration of [concept], flat design, 2-3 colors, clean lines, no text, centered composition, white background, print-ready, apparel graphic style

Two rules I enforce:

1. **No text in the generated image.** AI text rendering is still unreliable for print. I add all copy in Illustrator afterward so kerning and spelling are controlled.
2. **Ask for flat colors, not gradients.** Gradients print muddy on DTG at 150gsm tees. Flat fills stay crisp.

I run 4 variations per concept, pick one, upscale, then trace to vector in Illustrator with Image Trace at 12 colors. Vector files are mandatory — marketplaces and POD providers reject raster for scaling.

## Step 3: Typography that signals "insider"

The font choice is 60% of whether a tech buyer stops scrolling. My rotation:

- **JetBrains Mono** for code-adjacent lines ("while (true) { think(); act(); }")
- **Inter** for clean sans headlines
- **Space Grotesk** for slightly retro-futuristic feel

Sizes: headline at 48-64pt, body copy at 18-24pt, never below 14pt. Anything smaller than 14pt becomes illegible after DTG wash cycles.

Color pairings that have sold: black tee + white + one accent (electric blue #2563EB or amber #F59E0B). White tee + black + accent works for gift shoppers. I avoid red — it reads "error state" on agent shirts and tanks conversion.

## Step 4: Layouts by placement

- **Front-center chest**: 10-12 inch wide, 4-6 inches below collar. Best for single-hero concept.
- **Left chest + back**: small logo front (2.5 inch), full-width back (12-14 inch). Best for "team" or "conference" feel.
- **Sleeve print**: 2-3 inch, single word or icon. Pairs well with a clean front.

I build three mockups per design in Canva using provider templates, then export at 4500x5400px for Etsy and 3000x3000px for the POD provider's own listings.

## Step 5: Listing copy that finds buyers

Titles follow: `[Concept] + AI Agent + T-Shirt` plus one long-tail phrase. Example: "Retry Logic AI Agent T-Shirt Developer Gift Programmer Tee."

Tags: I fill all 13 on Etsy, mixing broad ("ai shirt") with narrow ("mlops merch", "agent loop shirt"). Descriptions mention the specific behavior so search engines index it — "This design features a retry loop motif referencing how AI agents handle failed tool calls."

## Numbers from my catalog

- 240 live listings, ~60% active at any time
- Average conversion rate: 2.1% on Etsy, 1.4% on Shopify
- Best seller: "Observe Think Act Repeat" loop design — 340+ units in 12 months
- Worst: a multi-concept "AI Agent Architecture" poster-shirt with 4 sales

## The honest limitation

Agent-themed shirts have a narrow audience, and that audience is honest. They'll comment if your "tool call" icon is wrong or your loop direction implies a non-terminating process. I've had three listings downvoted or commented on for technical inaccuracy. The trade-off is real: specificity drives conversion but demands correctness. If you're not willing to have a developer friend review your copy, stay in the broader "AI robot" lane — lower conversion, but no one fact-checks you.

One more thing: trends in agent frameworks move fast. A shirt referencing a specific framework name (LangChain, CrewAI, AutoGen) dates itself within a year. I stick to behaviors, not brand names, and that's the single decision that's kept my catalog evergreen.

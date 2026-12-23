# AI agents tee design

# How I Design 30 AI Agent T-Shirts a Month Using AI Agents

I run a print-on-demand shop that sells graphic tees with AI-agent themes — think shirts that say things like "I let the agent handle it" or feature little robot characters with headphones. Six months ago I was designing everything manually in Canva and getting maybe 4 shirts done a week. Now I use a small pipeline of AI agents and I'm at roughly 30 designs a month without working more hours. Here's the exact system.

## The Tool Stack

I keep this deliberately simple. Four tools, each with one job:

- **Midjourney v6** for base imagery (characters, icons, scene art)
- **Claude** for copywriting and prompt refinement
- **Canva Pro** for final layout, text placement, and print-ready export
- **Printify** for mockups and fulfillment

The agents I use are not fancy autonomous systems. They're structured prompt chains inside Claude Projects, each one tuned for a specific job. I have three: a research agent, a prompt agent, and a copy agent. That's it.

## The Pipeline, Step by Step

### Step 1: The Research Agent Finds Themes

I built a Claude Project with a system prompt that tells it to act as a merch trend analyst. I feed it a list of AI-agent-related phrases I've collected — things like "delegated," "autonomous," "human in the loop," "tool calls," "prompt engineer." The agent cross-references these against general apparel trends (minimalist text tees, retro pixel art, ironic corporate humor) and returns 10 shirt concepts with a one-line rationale each.

I run this once a week. It takes about 4 minutes. I pick the 5 best concepts and move on.

### Step 2: The Prompt Agent Writes Midjourney Prompts

This is where most people waste time. Writing good Midjourney prompts is a skill, and I'm mediocre at it. So I built a second Claude Project that takes a shirt concept and outputs 3 Midjourney prompts, each in a different visual style: flat vector icon, retro pixel art, and hand-drawn line art.

The system prompt includes my style guide: "no text in images, centered composition, transparent background, 2:3 aspect ratio, no gradients, max 3 colors." I also include 5 example prompts that produced good results, so the agent has a pattern to match.

Each prompt takes about 30 seconds to generate. I paste all 3 into Midjourney, get 4 variations each, and pick the best. That's 12 images per concept, roughly 5 minutes of active work.

### Step 3: The Copy Agent Writes Shirt Text

While images are generating, I run the third agent. It takes the same concept and writes 5 short text options — the kind of thing that goes on a text-heavy tee. Things like "I don't do the work, I orchestrate it" or "Agent mode: on."

The system prompt here is strict: max 8 words, no emojis, must be readable at 10 feet, must feel like something a developer would actually wear. I also tell it to avoid anything that sounds like a slogan generator — no "powered by AI" type phrases.

I pick the best text option, or none if the image is strong enough alone.

### Step 4: Assembly in Canva

This is the only manual step. I drop the image into a Canva template I set up with print-safe margins, add text if needed using my brand font (Inter for body, Space Mono for tech-feel text), and export as a 4500x5400px PNG at 300 DPI.

Each design takes about 8 minutes in Canva. 5 designs a week means 40 minutes.

### Step 5: Mockups and Listing in Printify

Printify's mockup generator handles the rest. I upload the PNG, select 3-4 blank products per design (usually a unisex tee, a hoodie, and a crop top), generate mockups, write a title and description (I have a template for this), and publish to Etsy.

The listing copy template I use: [Shirt concept as title] + "Soft, durable cotton tee featuring [one-line description of art]. Designed for people who build and ship with AI agents." Then 5 tags. Takes 3 minutes per listing.

## The Numbers

- Time per design end-to-end: roughly 15-18 minutes
- Time per week: about 2 hours for 5 designs
- Revenue per design in first 30 days: ranges from $0 to $90. Average around $18.
- Best performer so far: a shirt with a small pixel-art robot holding a clipboard, text reads "I delegate." It sold 23 units in its first month at $24.99.

## The Honest Limitation

Here's the trade-off I haven't solved: visual consistency. Each Midjourney generation is its own thing. My shop doesn't look cohesive — the pixel art shirt looks nothing like the line art shirt looks nothing like the flat vector shirt. A customer browsing my store sees 40 different visual styles.

I've tried using Midjourney's --sref and --cref parameters to lock a style, and they help somewhat, but the results still drift. I also tried generating everything in one style (flat vector only), which made the shop look more unified but cut my hit rate in half because variety is what sells in this niche.

So I'm trading brand cohesion for conversion rate. I think it's the right trade for where I am, but if I wanted to build a real brand instead of a product catalog, I'd need to solve this. My current plan is to pick 3 distinct visual styles and commit to them, but I haven't executed on it yet.

## What I'd Do Differently Starting Over

Skip the research agent's "trend analysis" step. It sounds smart but it's really just giving me concepts I could've brainstormed in 10 minutes. The real value is in the prompt agent and the copy agent — those save me actual skill I don't have. If I were starting fresh, I'd build just those two and spend the saved time on better product photography and SEO instead.

The research agent is nice to have. The other two are load-bearing.

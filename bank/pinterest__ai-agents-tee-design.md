# AI agents tee design

# How I Build AI Agent Workflows for T-Shirt Design Automation

I sell print-on-demand shirts, and for a long time my bottleneck was not design skill — it was throughput. I could make one decent design in an evening, but I needed dozens of variations to find the three that actually sold. So I built a small agent workflow that turns a niche keyword into a batch of finished, listing-ready shirt designs. Here is exactly how it works, what it costs, and where it breaks.

## The Stack I Actually Use

- **Agent framework:** LangGraph (Python). I chose it over AutoGen because the state graph model maps cleanly to my stages: research → prompt → generate → critique → export.
- **Image generation:** Midjourney via Discord API wrapper for hero art; SDXL on a local RTX 4090 for fast iterations and background variants.
- **Text/typography:** Claude for taglines and niche phrasing; Canva API for compositing text over art at print resolution.
- **Listing export:** a small script that writes title, tags, and description into a CSV formatted for Merch by Amazon and Redbubble.
- **Cost per batch of 20 designs:** roughly $4 in Midjourney credits plus electricity. Under $0.25 a design.

## The Workflow Step by Step

**1. Niche input.** I give the agent a single phrase — say, "fly fishing dad" — plus a target buyer (gift-giver, self-purchase, humor angle). The agent expands this into 8 sub-niches: "fly fishing dad who ties his own flies," "fly fishing dad retirement," and so on.

**2. Prompt generation.** For each sub-niche, the agent writes three Midjourney prompts: one graphic-only, one typographic, one combo. Prompts include explicit negative prompts ("no watermarks, no text artifacts, no photorealistic faces") and a fixed aspect ratio of 4:5 for shirt front printing.

**3. Generation and critique loop.** The agent fires prompts in parallel, downloads results, and runs a vision model over each image scoring it on: print clarity at small thumbnail, text legibility, and brand-safety (no accidental profanity in lettering). Anything scoring below 7/10 gets re-prompted once with modified instructions. One retry only — I cap it there to control cost.

**4. Compositing.** Approved art goes through Canva API templates: front placement at 14.5" wide, safe-zone padding of 1.5" from hem, text overlay at 48pt minimum. Exported as 4500x5400 PNG with transparent background.

**5. Listing copy.** The agent writes title (under 200 chars), 5 backend tags, and a 150-word description. I review these before upload — this is the one step I do not fully automate.

## The Honest Limitation

The agent is bad at humor timing. It can generate a shirt that says "I'd rather be fly fishing" a thousand times, but the jokes that actually sell — the ones with a specific, slightly off-kilter observation — still come from me. I estimate the agent handles 70% of the work and I handle the creative 30%. If I let it run fully autonomous, my designs drift toward generic, and conversion rate drops. So I treat it as a drafting tool, not a designer.

## What I Would Change

I would add a sales-feedback loop: pull which designs sold in the last cycle and feed those titles back as few-shot examples into the prompt generator. Right now it is open-loop. That is the next build, and I expect it to double the hit rate without changing the tooling.

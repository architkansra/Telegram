# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to automate my content pipeline. Most failed. The one that stuck isn't flashy—it's a boring chain of three specific tools that move work from "idea" to "published" without me touching the repetitive parts.

## The Pipeline That Survived

**Tool 1: Obsidian + Dataview for capture and triage**  
Every idea, scraped quote, or half-formed outline lands in a daily note. A Dataview query surfaces anything tagged `#to-process` across the vault. I review once each morning—five minutes, max 20 items. Anything that survives gets a `status:: active` tag and moves to the next stage.

**Tool 2: n8n for the heavy lifting**  
This is where the actual work happens. My main workflow:

1. Watches an Obsidian folder (synced via Syncthing) for new `.md` files with `status:: active`
2. Sends the content to Claude via API with a system prompt that enforces my voice guidelines—no hedging, specific numbers, one concrete example per section
3. Runs the output through a custom Python script that checks: word count per section (target 180-220), passive voice ratio (under 8%), and that every claim has a source or personal marker
4. Writes the cleaned draft back to Obsidian with `status:: review`

**Tool 3: Notion for final polish and publishing**  
A second n8n workflow picks up `status:: review` files, pushes to Notion where I do one read-through (usually 8 minutes), then hits the CMS via API. Total touch time per piece: ~15 minutes.

## The Numbers That Matter

- **Setup time:** 40 hours over two weekends
- **Maintenance:** 30 minutes per month (API key rotations, prompt tweaks)
- **Failure rate:** 12% of drafts need significant rewrites—usually because the source material was too thin
- **Cost:** $18/month for API calls, $5/month for n8n cloud, $0 for Obsidian/Syncthing/Notion personal tier

## The Honest Trade-off

This system eats creativity for breakfast. If I feed it a vague prompt like "write about productivity," it produces competent garbage. The workflow only works when I do the hard thinking first—defining the angle, gathering the specific data, deciding what I actually want to say. The automation handles structure and polish. It cannot handle insight.

I learned this after publishing three pieces that felt "right" but got zero engagement. The fourth piece, where I spent 45 minutes researching a specific workflow failure at a previous job and fed those exact details in, outperformed the previous three combined.

## What Broke Along the Way

- **Zapier:** Hit the 100-task limit on the free tier within week two. n8n self-hosted on a $4 DigitalOcean droplet solved it.
- **Notion API rate limits:** Batching writes in groups of 10 with 2-second delays fixed the 429 errors.
- **Claude context window:** Long-form pieces (>3,000 words) needed chunking. I added a preprocessing step that splits by H2, processes each section, then reassembles.
- **Obsidian mobile sync:** Syncthing on Android is flaky. I now capture on mobile via a simple Termux script that writes to the watched folder—ugly but reliable.

## The One Thing I'd Change

I'd build a feedback loop. Right now, performance data (views, time on page, scroll depth) lives in Google Analytics, disconnected from the prompt library. Connecting those metrics back to the system prompt—so the model learns which structures actually retain readers—would close the loop. But that's a 20-hour project minimum, and the current 88% success rate is good enough for now.

---

*This system runs on a $4/month VPS, three API keys, and a refusal to automate the thinking part. Your mileage will vary based on how much you're willing to front-load the hard decisions.*

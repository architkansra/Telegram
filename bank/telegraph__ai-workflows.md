# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months trying to string together ChatGPT, Zapier, and Notion into something resembling a system. Most of it failed. The breakthrough wasn't a new tool—it was accepting that AI workflows aren't magic. They're plumbing.

Here's the setup that stuck.

## The Core Loop

Every workflow I run now follows the same three-stage pattern: **Capture → Transform → Route**.

**Capture** means getting raw input into a single inbox without context-switching. I use a dedicated Gmail address (`workflow-inbox@mydomain.com`) and the iOS Shortcuts widget on my phone. Voice memo, photo of a whiteboard, forwarded email, highlighted text from Kindle—all land in that one inbox. No triage at capture time. Just dump.

**Transform** is where the LLM earns its keep. I run a single n8n workflow (self-hosted on a $6/month Hetzner VPS) that polls the inbox every 15 minutes. Each item gets classified by type: `meeting_notes`, `article_ideas`, `code_snippets`, `action_items`, `reference`. The prompt is 347 tokens, refined over 40 iterations. Key detail: I include a few-shot example for each category because zero-shot classification drifted after about 200 items.

**Route** pushes structured output to the right destination. Meeting notes → Obsidian daily note with `#meeting` tag. Article ideas → Notion database with status `backlog`. Code snippets → GitHub Gist (private) with language tag. Action items → Todoist with project and label. Reference → Raindrop.io with nested tags.

Total latency: ~8 seconds per item. Cost: ~$0.003 per item via GPT-4o-mini.

## The Prompt That Made It Work

The classification prompt lives in a text file version-controlled in my dotfiles repo. Here's the skeleton:

```
You are a classifier for a personal knowledge workflow. 
Input: raw text from multiple sources (email, voice, web, Kindle).
Output: JSON with fields: category, confidence, extracted_entities, suggested_title.

Categories:
- meeting_notes: discussions, decisions, action items from calls
- article_ideas: topics, angles, outlines for future writing
- code_snippets: reusable functions, config, debugging traces
- action_items: discrete tasks with owner and deadline
- reference: documentation, specs, pricing, research

Rules:
- If uncertain, default to reference
- Extract people, dates, tools, metrics as entities
- Suggested_title must be under 60 chars, imperative mood
```

I store few-shot examples in a separate JSON file (23 examples total) and inject them dynamically. This keeps the prompt maintainable and lets me A/B test by swapping the example set.

## Where the Time Actually Goes

The 12-hour savings claim breaks down like this:

- **Meeting synthesis**: 3 hrs/week → 45 min. I record via Granola (local-first, no bot in the call), drop the transcript in the inbox, get back structured notes with decisions highlighted and action items pre-populated in Todoist.
- **Research compilation**: 4 hrs/week → 1 hr. Forward newsletters, save tweets, clip PDFs. The workflow extracts key claims, sources, and contradictions into a Notion page tagged by project.
- **Content drafting**: 5 hrs/week → 2.5 hrs. Article ideas arrive pre-outlined with angle, target audience, and three reference links. I still write every word, but the blank-page problem is gone.

The remaining 2.5 hours? Review. Every Friday I spend 30 minutes auditing the previous week's routing. Misclassifications get corrected and fed back into the few-shot set.

## The Honest Trade-off

This system is brittle. If I change email providers, rename a Notion database property, or Todoist updates their API, something breaks. I've spent entire Saturdays debugging a webhook signature mismatch because n8n's OAuth token refreshed silently.

I mitigate this with a weekly "smoke test" workflow that sends a known-good test item through the full pipeline and alerts me via Telegram if any stage fails. But the maintenance tax is real: ~2 hours/month minimum. If you're not comfortable reading n8n execution logs and editing JSON in vim, this will frustrate you.

## Tools I Actually Pay For

- **n8n Cloud** ($20/mo) — I started self-hosted but migrated after the third VPS kernel panic. Worth it for the managed queue and retry logic.
- **Granola** ($10/mo) — Local recording, no meeting bot, excellent speaker diarization.
- **GPT-4o-mini API** (~$3/mo) — Cheap enough to classify everything without thinking about it.
- **Obsidian Sync** ($4/mo) — Encrypted, works offline, my notes survive platform death.

Everything else (Notion, Todoist, Raindrop, GitHub) runs on free tiers.

## What I'd Build Next

A feedback loop that learns from my corrections automatically. Right now I manually update the few-shot file. I have a prototype that writes misclassified items to a Google Sheet, I review weekly, and a script regenerates the example set. But the prompt engineering to make the LLM *use* its own correction history reliably? Still unsolved.

---

**Bottom line**: AI workflows work when you treat them like infrastructure—version-controlled, monitored, and boring. The magic isn't the model. It's the discipline to keep the plumbing clean.

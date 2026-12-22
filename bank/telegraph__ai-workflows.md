# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most created more work than they eliminated. Here's the system that stuck.

## The Problem Wasn't the Tools

I had ChatGPT Plus, Notion AI, Zapier, Make, and a half-dozen Chrome extensions. Each worked fine in isolation. The friction lived in the handoffs — copying context between windows, reformatting outputs, remembering which prompt lived where.

The breakthrough came when I stopped chasing "AI agents" and started designing **pipelines**.

## My Core Stack (And What Each Actually Does)

| Tool | Role | Monthly Cost |
|------|------|--------------|
| **Raycast + AI extensions** | Instant prompt library, global hotkeys | $8 (Pro) |
| **Obsidian + Text Generator plugin** | Local-first knowledge base, prompt templates | $0 (self-hosted) |
| **Make (formerly Integromat)** | Multi-step automation, webhooks, data transformation | $19 (Core) |
| **GPT-4o via API** | Heavy reasoning, code generation, analysis | ~$15-30 usage |
| **Claude 3.5 Sonnet via API** | Long-context synthesis, writing, nuance | ~$10-25 usage |

Total: **~$55-85/month** depending on volume. Cheaper than one junior hire.

## Pipeline 1: Research → Structured Notes (45 min → 8 min)

**Trigger:** I highlight text anywhere (browser, PDF, Kindle) and hit `Cmd+Shift+R`.

**Flow:**
1. Raycast captures selection + source URL + timestamp
2. Make webhook receives payload
3. GPT-4o-mini extracts: key claims, evidence, counterarguments, open questions (structured JSON)
4. Obsidian creates note via REST API with YAML frontmatter: `tags: [research, auto]`, `source:`, `date:`
5. Text Generator plugin runs my "synthesis template" — produces a 3-paragraph summary with inline citations

**Result:** 47 research notes last month. Zero manual formatting. The JSON structure means I can query later: "show me all notes where `counterarguments` mentions 'regulation'."

## Pipeline 2: Meeting Transcript → Action Items (20 min → 3 min)

**Trigger:** Zoom/Teams recording lands in Google Drive folder.

**Flow:**
1. Make watches folder → downloads → sends to Whisper API (via Replicate, $0.006/min)
2. Claude 3.5 Sonnet (200k context) receives full transcript + my "meeting template"
3. Output: decisions, owners, deadlines, blockers, follow-up questions — formatted as Obsidian tasks with `📅 due::` dates
4. Make pushes tasks to Todoist via API with project tags

**Limitation:** Whisper hallucinates proper names ~3% of the time. I still skim the raw transcript for names before trusting the output.

## Pipeline 3: Draft → Polish → Publish (90 min → 25 min)

**Trigger:** I drop a messy markdown file in `/Obsidian/_drafts/`.

**Flow:**
1. Make watches folder → triggers on new file
2. GPT-4o runs "structure pass": checks logical flow, suggests section reorder, flags unsupported claims
3. Claude runs "voice pass": applies my style guide (short sentences, active verbs, no hedging, specific numbers)
4. Both outputs appear as comments in the Obsidian file via API
5. I accept/reject in 5 minutes, hit `Cmd+Shift+P` → publishes to Ghost via API

**My style guide** is a 200-word markdown file the prompts reference. Updating it once changes behavior everywhere.

## The Meta-Workflow: Building Pipelines Faster

I treat pipeline creation as its own pipeline:

1. **Spec** → I write a one-pager in Obsidian: trigger, inputs, desired output, failure modes
2. **Scaffold** → Raycast snippet generates Make scenario skeleton with webhook, error handling, logging
3. **Prompt engineering** → I test prompts in a dedicated Obsidian note using Text Generator's "compare models" view
4. **Deploy** → One click promotes from dev to prod environment in Make
5. **Monitor** → Daily digest email shows: runs, errors, avg latency, token cost

Last month: **23 pipelines live, 1,847 runs, 2.3% error rate, $47 API spend.**

## What Broke (And What I'd Do Differently)

**Make's error handling is opaque.** When a webhook fails, the UI shows "scenario incomplete" but not *which* module choked. I added a custom "error catcher" module to every scenario that logs full payload + stack trace to a Google Sheet. Works, but shouldn't be necessary.

**API costs spike unpredictably.** A single 200k-token Claude call costs $0.60. One runaway loop = $60. I hard-coded `max_tokens` limits in every Make HTTP module and set a daily budget alert at $5.

**Context rot.** My prompts reference "the current project" but that meaning shifts. I now version prompts in Git (Obsidian folder is a repo) and tag each pipeline with the prompt commit hash. Rollback takes 30 seconds.

## The Honest Trade-off

This system demands **maintenance discipline**. When I skip the weekly review (check error logs, prune dead pipelines, update style guide), quality degrades within two weeks. The automation doesn't run itself — it runs *me*.

If you want zero maintenance, use Notion AI or ChatGPT Projects. You'll get 60% of the value for 10% of the effort. But you'll hit the same ceiling I did: **context switching stays manual.**

The pipelines above eliminated the switching. That's the 12 hours.

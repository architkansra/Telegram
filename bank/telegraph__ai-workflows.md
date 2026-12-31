# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I used to spend Sunday evenings drowning in administrative sludge. Transcribing client calls. Formatting show notes. Turning raw transcripts into LinkedIn posts. Writing follow-up emails that all sounded vaguely similar. The work wasn't hard—it was just *volume*, and it ate the time I needed for actual strategy.

Six months ago, I built a workflow that handles 80% of that sludge automatically. Here's the system, the tools, and the one place it still falls short.

## The Core Loop

Every client engagement generates three assets: a recorded call, a raw transcript, and my handwritten notes. The workflow turns those into:

1. A cleaned, speaker-labeled transcript
2. A one-page strategic summary with action items
3. Three LinkedIn posts tailored to different angles
4. A follow-up email draft for the client
5. A Notion page tagged and filed in the project database

Total human time: 12 minutes per engagement. Down from 90.

## The Stack

**Transcription:** Whisper API (openai/whisper-large-v3) via a simple Python script. Costs roughly $0.006 per minute of audio. I batch-process overnight—drop MP3s in a folder, wake up to JSON files with timestamps and speaker labels.

**Cleaning:** A GPT-4 prompt that removes filler words, fixes proper nouns (it learns client-specific terminology after 2-3 examples), and structures into logical sections. Temperature 0.3. Cost: ~$0.15 per hour of audio.

**Summarization:** Same model, different prompt. Extracts decisions, blockers, owners, deadlines. Outputs markdown that drops straight into Notion via API. I built a tiny Flask endpoint that Notion's webhook hits—no Zapier tax.

**Content repurposing:** Three separate prompts for LinkedIn: one "lesson learned" angle, one "behind the scenes" angle, one "framework" angle. Each produces 1300-1600 characters with a hook, body, and CTA. I review, tweak maybe 20%, schedule.

**Email drafts:** Prompt includes client context (industry, communication style, last 3 emails). Outputs a draft in my voice—short paragraphs, direct language, one clear ask. I send 90% as-is.

## The Numbers

| Task | Before | After | Time Saved |
|------|--------|-------|------------|
| Transcript cleanup | 25 min | 3 min | 22 min |
| Strategic summary | 20 min | 4 min | 16 min |
| 3 LinkedIn posts | 35 min | 8 min | 27 min |
| Follow-up email | 10 min | 2 min | 8 min |
| Notion filing | 5 min | 0 min | 5 min |
| **Total** | **95 min** | **17 min** | **78 min** |

Across 8-10 engagements weekly, that's 10-13 hours back. The API costs run $40-60/month. My effective hourly rate on the saved time: $300+.

## The Honest Limitation

The workflow fails on **nuance detection**.

It catches explicit decisions ("we'll launch June 15"). It misses implied ones ("the team seems hesitant about the timeline" → no action item created). It doesn't hear the pause before a client says "that works." It can't flag that a stakeholder wasn't in the room but should have been.

I tried adding a "read between the lines" prompt. It hallucinated risks that weren't there. False positives erode trust faster than false negatives.

So I still listen to every call at 1.5x speed while the scripts run. Ten minutes of passive listening catches what the model misses. The workflow handles the *mechanics*; I handle the *judgment*.

## What You'd Need to Replicate This

- Basic Python (requests, json, pathlib)
- OpenAI API access (GPT-4 + Whisper)
- Notion API token + database ID
- A folder-watching script (watchdog library) or cron job
- 3-5 examples of your actual output for few-shot prompting

The code isn't clever. It's plumbing. The value is in the prompts—each one refined through 20+ iterations against real work. Start with one task. Get it to 90% reliability. Then chain the next.

The system doesn't replace thinking. It replaces the typing between thoughts.

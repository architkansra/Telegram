# AI workflows

# The AI Workflow I Rely On to Turn One Idea Into Ten Assets

I used to treat AI like a fancy search box. I’d type a prompt, get a answer, then manually copy it into three different tools. That worked, but it was slow and the quality drifted because every step started from scratch. The shift came when I stopped asking AI for finished pieces and started chaining small, boring tasks into one repeatable workflow. Now one raw idea becomes a transcript, a summary, three social posts, a newsletter blurb, and a thumbnail prompt without me touching the keyboard between steps.

Here is the exact workflow I run, the tools I use, and the one place it still breaks.

## The Stack

- **Transcription:** Whisper (local) for audio, or a hosted equivalent when I’m on mobile
- **Orchestration:** n8n self-hosted on a cheap VPS; Zapier when I need a trigger that n8n doesn’t support natively
- **Models:** GPT-4 for structure and reasoning, Claude for long-form drafting and tone correction
- **Storage:** Notion database as the single source of truth; Google Sheets for anything numeric
- **Delivery:** Buffer for scheduling, Mailchimp for the newsletter send

Total monthly cost lands around $40–$60 depending on transcription volume. The VPS is $6, the rest is API usage.

## The Workflow, Step by Step

**1. Capture.** I record a 5–10 minute voice memo on my phone. The file lands in a watched folder via Syncthing. No cloud upload delay, no manual export.

**2. Transcribe.** A Whisper node runs locally and drops a raw transcript into Notion with a status of “raw.” This takes roughly 2 minutes for a 10-minute file on my hardware.

**3. Clean.** A Claude prompt removes filler, fixes proper nouns, and adds speaker labels if needed. Output is a clean transcript with a word count. I keep this step separate from drafting because mixing cleanup and creation produces muddy copy.

**4. Extract structure.** GPT-4 reads the clean transcript and returns a JSON object: title ideas (5), key claims (3), quotable lines (5), and a one-sentence thesis. I enforce JSON because freeform summaries drift.

**5. Draft assets in parallel.** Four separate prompts, each fed only the JSON from step 4, not the full transcript:
- A 150-word newsletter blurb
- Three short social posts, each under 280 characters
- A long-form outline with H2s
- A thumbnail prompt with subject, emotion, and text overlay

**6. Human gate.** Everything lands in a Notion view called “Review.” I spend 10–15 minutes editing. This is non-negotiable. The workflow saves drafting time; it does not remove my judgment.

**7. Publish.** Approved items move to a “Ready” status and push to Buffer or Mailchimp via webhook. The original voice memo moves to an archive folder.

## Numbers From a Typical Run

- Raw idea to review queue: 8–12 minutes
- My editing time: 10–15 minutes
- Total assets produced: 10 (transcript, summary, 3 social posts, newsletter blurb, long-form outline, thumbnail prompt, 2 quote cards)
- Cost per full run: roughly $0.15–$0.30 in API calls
- Before this workflow, the same output took me 2–3 hours of scattered work

The biggest gain wasn’t speed. It was consistency. Because every asset derives from the same JSON structure, the messaging stays aligned across channels.

## The Honest Limitation

This workflow is terrible for anything requiring original research, legal precision, or deep emotional nuance. The models compress toward the average, so if my voice memo contains an unusual argument or a personal story with specific details, the parallel drafting step tends to flatten it. I catch this in review, but it means I still write the most personal pieces by hand. I also would not run client-facing or medical-adjacent copy through it unsupervised. The human gate is a feature, not a formality.

If you build one of these, start with the capture step and add one transformation at a time. The temptation is to automate everything on day one. I did that and spent a week debugging prompts instead of publishing. Build the pipe, then widen it.

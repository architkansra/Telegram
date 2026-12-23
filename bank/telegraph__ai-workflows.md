# AI workflows

# How I Built AI Workflows That Actually Save Time Instead of Creating More Work

I spent six months trying to automate my content pipeline with AI. The first three months made everything slower. Here's what finally worked.

## The Problem Wasn't the Tools

I started with the usual stack: ChatGPT for drafting, Notion for organization, Zapier for connections. On paper it looked clean. In practice, I spent more time fixing broken prompts and debugging API limits than writing.

The breakthrough came when I stopped trying to automate *decisions* and started automating *handoffs*.

## My Current Pipeline (Numbers Included)

**Input stage:** Voice memos → Whisper API → raw transcript. Cost: $0.006 per minute. A 20-minute ramble costs twelve cents and gives me 2,800 words of messy material.

**Structure stage:** I paste the transcript into a Claude prompt with a fixed template: "Extract three core arguments, five supporting examples, and any counterarguments. Output as structured JSON." This runs in 15 seconds. Cost: ~$0.03 per piece.

**Drafting stage:** The JSON feeds into a second prompt that writes the first draft in my voice. I trained this on 50 of my published pieces. It gets me 70% there. I spend 25 minutes editing a 1,500-word piece versus 90 minutes writing from scratch.

**Review stage:** A third prompt checks for my common tics—hedging language, passive voice, buried leads. It flags 12-15 issues per piece. I accept maybe 60%.

**Publish stage:** Manual. I still copy into the CMS, add images, hit publish. Tried automating this. The CMS API kept breaking. Not worth the maintenance.

## The Tools That Stayed

- **Whisper (OpenAI API)** for transcription — cheaper and more accurate than Otter or Descript for my accent
- **Claude 3.5 Sonnet** for structure and drafting — handles long context better than GPT-4 for my use case
- **A single Notion database** with status fields: Raw → Structured → Draft → Edited → Queued
- **TextExpander snippets** for the prompts — I type `;ai-structure` and the full prompt pastes in

Total monthly cost: ~$40. Time saved: 6-8 hours per week.

## The Honest Trade-off

The system fails on pieces requiring original reporting or interviews. I tried feeding interview transcripts through the same pipeline. The structure prompt hallucinates quotes. The drafting prompt invents details. Now I flag those pieces manually and write them the old way.

Also: the voice training drifts. Every 20 pieces or so, the drafts start sounding generic again. I re-run the training with 5 recent edited pieces. Takes 10 minutes. If I skip it, quality drops noticeably.

## What I'd Tell My Past Self

Don't build the whole pipeline at once. Automate the step that hurts most. For me, that was the blank page. Everything else followed.

The best workflow isn't the most automated. It's the one you actually maintain.

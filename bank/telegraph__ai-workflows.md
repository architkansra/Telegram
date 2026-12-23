# AI workflows

# How I Run Three AI Workflows That Save Me 14 Hours a Week

I build content systems for a living, and for a long time my AI use looked like most people's: paste a prompt, copy the output, paste again, curse at the formatting, repeat. Then I watched a freelancer friend automate her entire client onboarding pipeline with three chained steps and a webhook. That weekend I rebuilt how I work. The difference is not smarter prompts. It is workflows: defined inputs, defined outputs, and human checkpoints in the exact places where judgment matters.

Here is the stack I actually run, with the honest cost of each.

## Workflow 1: Research synthesis, 4 hours down to 45 minutes

Input: a topic, a target audience, and a deliverable type (article, email sequence, product page). Output: a structured brief with sources, angles, and a rough outline.

Tools: a feed reader with saved searches, Perplexity for first-pass sourcing, Claude for synthesis, a Notion template.

Steps:
1. I drop 8 to 12 source links into a Notion page. Takes 6 minutes.
2. I run a prompt that extracts claims, stats, and quotes, and flags anything that looks unverifiable. Takes 3 minutes.
3. I read the flagged items and kill the weak ones. This is the human checkpoint. Takes 15 minutes.
4. Claude drafts the brief in my template format. Takes 2 minutes.
5. I edit. Takes 20 minutes.

Trade-off: Perplexity hallucinates citations. I have caught it inventing a study title that sounded real. The flagged-claims step exists because of that. If I skip it, I lose trust in the whole brief.

## Workflow 2: Draft production, 6 hours down to 90 minutes

Input: the approved brief. Output: a first draft in my voice, 80 percent complete.

Tools: Claude with a system prompt containing 6 past articles of mine, a style guide doc, and a banned-phrases list.

Steps:
1. Brief goes in. Claude outputs section by section, not the whole piece at once. I request this because long single outputs drift.
2. Each section gets a 30-second scan before I ask for the next. If the voice is off, I correct once with a specific example. Takes 10 minutes total.
3. Full draft assembled. I run a pass for rhythm: sentence length variation, cut hedges, kill passive voice. Takes 40 minutes.
4. Final read aloud. Takes 10 minutes.

The system prompt is 1,200 words. It took me a Saturday to write. It is the single highest-leverage artifact in my business.

Honest limitation: Claude still overuses "crucial" and "robust." I have not fully trained it out. The banned-phrases list catches most of it but not all.

## Workflow 3: Repurposing, 3 hours down to 25 minutes

Input: one finished long-form piece. Output: 5 LinkedIn posts, 3 email newsletter snippets, 1 thread outline, 1 short video script.

Tools: a Claude Project with my voice samples, a Make scenario, Notion.

Steps:
1. Paste the article into the Project. Ask for 5 LinkedIn hooks based on distinct sections. Takes 2 minutes.
2. I pick 3. Ask for full posts with a specific constraint: under 180 words, one concrete example each, no emoji. Takes 3 minutes.
3. Email snippets: extract 3 quotable passages, frame each as a question. Takes 2 minutes.
4. Thread outline: 7 tweets, each one idea, each under 240 characters. Takes 2 minutes.
5. Video script: 45 seconds, hook in first 3 seconds, one takeaway. Takes 2 minutes.
6. Everything lands in Notion via Make. Takes 1 minute.

Trade-off: the repurposed pieces are competent but rarely great. They need a human pass to add a personal detail or a sharper edge. I budget 15 minutes of editing across the batch. If I skip that, the output reads like everyone else's.

## The numbers

Before: 13 hours per week on research, drafting, and repurposing for one client deliverable cycle.
After: 2 hours and 40 minutes.
Cost: $20 per month for Claude Pro, $16 for Make, $12 for Perplexity. Total $48 monthly.
Payback: I bill by the hour on some projects and by value on others. On hourly work, the saved 10 hours 20 minutes at my rate covers the tool cost in under a day.

## The three rules that made this work

1. One input, one output per step. Chaining only happens after each step is reliable on its own.
2. Human checkpoints go where being wrong is expensive. For me that is sourcing and final voice.
3. The system prompt is a product. I version it, test it, and update it quarterly. My v4 is dramatically better than v1.

## What I would not automate

Client communication. Proposals that require reading the room. Anything where a misread tone costs a relationship. AI can draft the words. It cannot read the silence between them.

If you take one thing from this: write the system prompt first. Everything else is plumbing.

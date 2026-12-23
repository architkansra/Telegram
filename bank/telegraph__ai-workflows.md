# AI workflows

# The Four-Step AI Workflow That Took My Research Time From 90 Minutes to 25

I used to spend 90 minutes every morning reading feeds, copying quotes into a notes app, and outlining before I could write a single paragraph. The reading wasn't the problem — the problem was that I had no system for turning it into something useful. Notes piled up. Outlines got abandoned. By lunch I'd have 40 tabs open and zero drafts.

This is the workflow I landed on after about six months of trial and error. It is not clever. It is boring on purpose, and that is why it stuck.

## Step 1: Capture with a hard cap

Every piece of input goes into Obsidian within 30 seconds of encountering it. Not a polished note — a raw quote, a link, or a half-formed thought with one sentence of context. The rule is that I never close a tab until it is captured or deliberately discarded.

The constraint that made this work: I capped it at 12 captures per day. Before the cap, I hoarded. After the cap, I started judging whether something was actually worth keeping. Most things weren't.

Tools: Obsidian (free), plus the QuickAdd plugin so I can append to a daily note without opening the app properly.

## Step 2: A weekly triage, not a daily one

Daily triage is a trap. You end up re-reading the same notes and feeling productive while producing nothing. I triage once a week, on a fixed day, for 45 minutes maximum.

Triage means: group captures into themes, delete anything older than two weeks that I haven't touched, and promote three to five items into "active projects" — notes with a stated question at the top. The question is the thing I'm trying to answer, not a topic. "What makes a habit stick?" is a topic. "Why did I abandon the last three habit trackers I tried?" is a question. The question is what drives the next step.

## Step 3: AI only enters here

This is the part people get wrong. I do not let AI touch my reading or my notes. If the model summarizes your sources, you never develop the instinct for what matters. AI enters at step three, after the question is written.

The prompt I use, saved as a template:

> You are helping me answer this specific question: [question]. Below are my raw notes. Do not summarize them. Identify the three strongest tensions or contradictions between them, name the single assumption I am probably making that the notes don't support, and propose one outline that would force me to resolve that tension. Output in under 400 words.

I run this against Claude with a 200k context window, feeding it the active project note plus the three to five promoted captures. The output is not a draft. It is a diagnostic. I read it, disagree with at least one of its points (if I agree with all of them, the question was too easy), and then write the actual outline myself.

## Step 4: Drafting with a constraint, not a prompt

When I draft, I paste the outline into a separate document and write without AI assistance for the first pass. The only AI use here is a final check prompt:

> Here is my draft. List every claim that is not supported by something I could point to in the notes above. Do not rewrite. Just list.

This catches the drift that happens when you've been writing for an hour and start asserting things you believe but didn't earn.

## The honest trade-off

The trade-off is speed at the front. This workflow is slower than "ask ChatGPT to write me an article about X." If I needed ten mediocre posts a week, I would do that. I don't. I need two or three pieces a month that I'm willing to put my name on. The 90-minutes-to-25 claim is real for the research phase, but the writing phase is still mostly mine, and it still takes a couple of hours. AI didn't make me faster at writing. It made me faster at knowing what to write about.

If you adopt only one thing from this, adopt the question-as-gate in step two. Everything else is optional. A vague question produces vague AI output, which produces vague writing, and no tool fixes that.

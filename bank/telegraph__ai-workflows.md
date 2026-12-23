# AI workflows

# The AI Workflow That Replaced Three Hours of My Week (And the One Step I Still Do by Hand)

I used to spend about three hours a week moving information from one place to another. Not thinking. Not writing. Moving. Copying podcast transcripts into a notes doc, pulling out the three quotes worth keeping, drafting an email summary for my team, and filing everything in the right folder. Necessary work, but none of it required judgment. It required attention, and attention is the thing I run out of first.

So I built a small AI workflow. Nothing clever. Four steps, two tools, and one place where I deliberately refused to automate. Here it is.

## Step 1: Capture the raw material in one place

Every workflow I've tried that spans multiple apps has broken within a week. The first rule: one inbox. Mine is a single folder in my notes app called "inbox." Anything that needs processing goes there — a transcript, a forwarded email, a screenshot, a voice memo. I don't sort on the way in. Sorting is a decision, and decisions are what I'm trying to save.

The only discipline is daily: clear the inbox to zero or move everything to a "backlog" note. If I skip two days, the pile becomes a project and I stop touching it. That's the whole trick.

## Step 2: Run one prompt, not five

The mistake people make with AI workflows is chaining prompts. "Summarize this." Then "Now extract quotes." Then "Now format as email." Each step sounds fine; together they take longer than doing it by hand, and the output degrades at every handoff.

Instead I use one prompt with three sections, in this order:

1. **Extract** — "Pull the 5 strongest quotes from this transcript. Each quote must be under 25 words. Include the timestamp."
2. **Summarize** — "Write a 4-sentence summary for a teammate who was not in the meeting. Sentence 1: what was decided. Sentence 2: what is open. Sentence 3: next owner. Sentence 4: deadline if mentioned."
3. **File** — "Suggest a filename and one folder from this list: [projects, clients, research, personal]."

I paste the raw transcript, run the prompt once, and get everything back in one response. Total time: about 40 seconds of me, plus 20 seconds of waiting.

## Step 3: Review with a 90-second rule

This is where most people hand the wheel to the model and it goes wrong. AI is confident about quotes. It will quietly swap a word, drop a "not," or attribute a sentence to the wrong speaker. So I review every quote against the original transcript. Every one. I give myself 90 seconds per item. If a quote doesn't check out in 90 seconds, I delete it rather than fix it. A wrong quote in a team email costs more than a missing quote.

The summary I trust more, but I still read it. I'm checking for one specific failure: the model loves to invent deadlines. If "deadline if mentioned" returns a date, I verify it exists in the source. If it doesn't, I cut the sentence.

## Step 4: The one step I do by hand

I write the email myself. Not the summary — the actual email. The model drafts one and it's always fine, and "fine" is the problem. Fine emails get read and forgotten. I want the email to sound like me on a day I have energy, which means I rewrite the opening line and the closing line by hand every time.

That takes about 60 seconds. It's the only part of the workflow that requires taste, and taste is the part I'm not willing to outsource.

## What this actually saves

Before: roughly 3 hours a week across 6-8 items. After: about 35 minutes total, including the hand-written email lines. The math is unglamorous but real — I reclaimed about two and a half hours, which is most of a Tuesday afternoon.

## The honest trade-off

Here's the cost nobody mentions. The workflow works because I have a fixed list of folders and a fixed prompt. The moment I start customizing per item — "actually this one needs a different summary length" — I'm back to deciding, and the savings evaporate. The system only works if I let it be slightly worse than a bespoke version would be. That's the trade: consistency over quality, every time. If you can't tolerate "good enough" on the small stuff, automation will frustrate you more than it helps.

Start with one workflow. One inbox, one prompt, one review rule, one hand-written step. Get that to muscle memory before adding a second. The second workflow is where most people quit, because the first one felt like a system and the second one feels like a job.

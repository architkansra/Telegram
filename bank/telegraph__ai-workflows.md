# AI workflows

# How I Rebuilt My Workday Around Three AI Workflows That Actually Stick

I used to treat AI like a search engine with better grammar. Ask a question, get an answer, close the tab. It took me an embarrassing amount of trial and error to realize the real leverage was not in single prompts but in repeatable workflows — sequences of steps that run the same way every time, with me as the checkpoint rather than the engine.

Here are the three workflows I now run daily, plus the one place where I deliberately stop and do the work myself.

## Workflow one: the morning triage

I have a recurring meeting dump. Emails, messages, and notes from the previous day pile up into one folder. Each morning I run them through a simple chain:

1. Paste everything into a single document.
2. Ask the model to sort items into three buckets: needs a decision today, needs a reply but not today, noise.
3. For bucket one, ask for a one-line summary of the actual question being asked, not the email.
4. For bucket two, draft short replies I will review, not send.
5. Leave bucket three alone.

The whole thing takes about four minutes. The gain is not speed — it is that I stop re-reading the same email three times. The model's sorting is wrong roughly one in seven times, usually when someone buried the real ask in paragraph four. I catch it by reading only the bucket-one summaries.

## Workflow two: the drafting loop

I write long-form pieces, and the blank page is where I lose time. My loop is mechanical:

1. Dictate or type a rough outline — messy, half sentences, arrows, fragments.
2. Ask the model to expand each bullet into a full paragraph without polishing.
3. Read the result and mark lines that are wrong or flat.
4. Feed only the marked lines back with a note about what is missing.
5. Repeat twice, then write the final version myself from the accumulated draft.

The model never produces the final text. It produces scaffolding. The difference in my output is measurable: pieces that used to take a full day now take roughly three hours, and the quality holds because the last pass is mine. If I let the model do the final pass, the voice flattens into something generic within two paragraphs.

## Workflow three: the review pass

Before anything leaves my hands, I run a structured review. I paste the draft and ask four separate questions, one at a time, never combined:

- What claim here is least supported?
- Which sentence would a skeptical reader underline?
- What is the strongest counterargument I did not address?
- Where did I assume knowledge the reader does not have?

I answer each in the margin, then revise. Combining these into one prompt gives mushy answers. Asked separately, each question lands differently and I have caught real errors — a statistic I misremembered, an argument I had half-built, a term I used without defining.

## The honest limitation

These workflows save me roughly two hours a day. The cost is that my first drafts got worse before they got better. When you outsource the easy parts, the hard parts stand out, and for a while I leaned on the model for transitions and structure I should have been practicing. I had to deliberately write one piece a week with no AI assistance to keep that muscle from atrophying. That is the trade-off nobody mentions: automation of the comfortable parts can quietly erode the skills that make the uncomfortable parts possible.

A few tools matter less than the habits. I use a general-purpose model with a long context window, a plain text editor, and a timer. The model costs a monthly subscription; the editor and timer cost nothing. What matters is the discipline of the loop — checkpoint, revise, repeat — not the particular brand.

If you are starting from nothing, pick one workflow, run it for two weeks without changing it, and only then add a second. Changing the system while you are still learning it is the fastest way to abandon it.

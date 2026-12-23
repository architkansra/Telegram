# AI workflows

# How I Built an AI Workflow That Survives Busy Weeks

I used to lose about 47 minutes on every client brief: transcribing calls, hunting for decisions, and shaping rough notes into something readable. The work was not difficult, but it was repetitive, and repetition made me sloppy. I now run the same process in roughly 12 minutes, with a five-step workflow built around four ordinary tools: Otter for transcription, Notion for capture, Claude for drafting, and Zapier for handoff.

The workflow is deliberately boring. Boring is the point.

## Step 1: Capture the raw material in one place

Every call, voice note, and email thread goes into a single Notion database called “Source Inbox.” Each entry has only four fields: client, deliverable, source type, and link. I do not summarize during capture. Summarizing early is where details die, so I paste transcripts, screenshots, or voice-note exports as attachments and leave the interpretation for later.

The rule I follow is simple: if a fact is not in the source record, it does not belong in the draft. This one rule has saved me from more embarrassing corrections than any prompt trick.

## Step 2: Normalize before drafting

Before any model sees the material, I run a two-minute normalization pass. I remove obvious duplicates, mark the three decisions that matter, and delete small talk. I also redact client names, account numbers, and anything covered by a confidentiality agreement. The normalized note is usually 300 to 500 words, even when the original transcript runs 3,000.

This step is manual on purpose. It is the hand on the steering wheel.

## Step 3: Draft with a fixed prompt template

I use the same prompt every time. It reads like a job description, not a clever request:

> You are an editor turning rough notes into a client-facing brief. Use only facts in the notes. Write 250 to 350 words. Use three headings: “What was decided,” “What happens next,” and “Risks or open questions.” Keep all numbers, names, and dates exactly as written. If a point is unclear, write “unclear” instead of guessing.

The fixed prompt matters more than the model. When I experimented with looser instructions, drafts became polished and wrong. When I constrained the output, the drafts became plain and useful, which is what a client brief should be.

## Step 4: Verify every number and name

This is the step I refuse to automate. I read the draft beside the normalized note and check each figure, proper noun, and commitment. If one item is wrong, I reject the draft and ask for a rewrite with a note such as “the budget figure is 14,500, not 45,000.” That sentence is usually enough to fix the error.

My honest average is six minutes of verification per brief. On a good day it is three; on a messy call it is ten. The workflow still saves time, but not because the model is perfect. It saves time because the model does the first pass and I do the last.

## Step 5: Hand off through Zapier

Approved drafts go into a Google Doc folder named by client and deliverable. Zapier then posts a short Slack message to the client channel with the link, a one-line summary, and the phrase “Draft ready for review.” I keep the automation at the end of the chain, where a mistake is visible and easy to correct, rather than at the beginning, where it can contaminate everything downstream.

## The trade-off

The limitation is real: this workflow is fast only when the source material is complete. If a call was vague, no prompt can rescue it. In those cases I add a fifth field, “missing information,” and send the client a short follow-up before drafting. That adds a day to the process and removes the illusion that AI can replace a clear conversation.

I also learned not to chase perfect prompts. A prompt that works 90 percent of the time is enough if the remaining 10 percent is caught in verification. The goal is not an autonomous system; it is a reliable assistant with a human checkpoint at the center.

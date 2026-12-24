# AI workflows

# The AI Workflow That Actually Stuck in My Daily Work

I tried thirty-seven different AI workflows before one stuck. That is not a typo. I counted. Most of them were demos dressed up as systems: clever prompt chains that worked once on a Tuesday afternoon and fell apart the moment a real deadline arrived. What finally worked was boring, repetitive, and built around a single principle I had been ignoring.

**The principle:** AI is a drafting engine, not a decision engine.

Once I stopped asking it to decide things and started asking it to draft things, the whole picture changed.

## The Three-Stage Workflow

My current workflow has three stages. Each one takes a different amount of time and uses a different tool.

### Stage 1: Capture (5 minutes, no AI)

Before touching any AI tool, I write down what I am actually trying to accomplish. Not what the tool should do. What I, the human, need to deliver. A paragraph, a report, a bug fix, a proposal.

This sounds obvious. It is not. I used to open ChatGPT first and figure out the task inside the chat. That produces wandering, scope-creeped output every single time.

I use a plain text file. No app, no template. Just a note that says: "Output needed: ___." Then "Audience: ___." Then "Done when: ___."

### Stage 2: Draft Generation (10 minutes, one tool)

I pick one AI tool and stay with it for the whole draft. Tool-switching mid-draft is the silent killer of AI workflows. I have seen people generate an outline in Claude, expand it in ChatGPT, then polish in Gemini. The tonal seams show. Every time.

My tool of choice is Claude for long-form writing and Cursor for code. The reason is boring: I learned their quirks. I know that Claude over-uses em dashes. I know that Cursor sometimes invents file paths. Knowing the failure modes is more valuable than the raw capability.

The prompt I use is not clever. It is structured:

```
Task: [from my capture note]
Audience: [from my capture note]
Format: [exact structure, e.g., "800 words, 4 headers, no intro paragraph"]
Constraints: [what NOT to include]
First draft only. Do not polish.
```

The "first draft only" line matters. Without it, the model spends tokens making things sound finished, which makes them harder to edit.

### Stage 3: Human Edit (15 minutes, no AI)

This is where the actual work happens. I read the draft aloud. I cut sentences that exist only to sound intelligent. I verify every number, name, and claim against a primary source. I add the one specific anecdote or detail that no model could have known.

This stage takes longer than generation. That is correct. Generation is cheap. Judgment is not.

## The Numbers

Over six months of tracking, this workflow produced:

- 40% less time per deliverable (measured against my own pre-AI baseline, not against other people)
- Zero instances of factual errors reaching a client
- One instance of a hallucinated citation that I caught in stage three and removed

The hallucination was in a marketing piece. The model invented a statistic about email open rates. It sounded perfect. It was fabricated. Stage three saved me.

## The Honest Limitation

Here is the trade-off I promised to mention.

This workflow is slower than pure AI generation. If your goal is volume, this is not your system. A competitor using raw, unedited AI output will publish ten pieces in the time I publish three.

But my three pieces do not get retracted. They do not hallucinate. They carry my voice because I rewrote the sentences that mattered. The limitation is speed. The benefit is that I still have a reputation next year.

## What I Would Tell Someone Starting Today

Pick one tool. Learn its failure modes. Build a capture note habit. Edit by reading aloud. Do not optimize for speed first.

The workflow that stuck was never the fanciest one. It was the one I could still follow at 11pm on a night when I was tired and the deadline was real. That is the only test that matters.

# AI workflows

# The AI Workflow I Use When a Task Is Too Big to Hold in My Head

I have a filing cabinet problem. Not the physical kind — the mental kind. A project lands on my desk that involves too many moving parts to keep in working memory at once: a research brief, a draft, three rounds of feedback, and a final polish. For years I tried to solve this with bigger monitors and longer to-do lists. What actually fixed it was building a repeatable workflow where the AI does the remembering and I do the deciding.

Here is the exact pipeline I run, warts included.

## The Setup: Three Buckets, One Brain

I keep everything in plain-text markdown files. No fancy app, no database. The reason is boring but important: markdown is readable by every model I use, and I can diff changes in Git if a workflow step goes sideways. My folder structure for a project looks like this:

```
project/
  01-brief.md
  02-research.md
  03-draft-v1.md
  04-feedback.md
  05-final.md
  _context.md
```

The `_context.md` file is the secret weapon. It holds the project's goal, audience, tone, and constraints in about 200 words. Every prompt I send starts by pasting that file in. I used to skip this step and re-explain the project each time. That ate roughly fifteen minutes per session and introduced drift — the model would forget constraints by turn four.

## Step One: Decompose Before Generating

When a brief arrives, I do not ask for a draft. I ask for a skeleton. My prompt is roughly:

> "Given this brief, propose a 5-section outline with the core claim of each section. Do not write prose. Flag any section where the brief is ambiguous."

This takes about ninety seconds. The flags are the valuable part. Roughly one in three briefs has a hole I did not notice — a missing audience definition, a contradictory word count, a deliverable that implies two formats at once. Catching that before drafting saves me from rewriting later.

I review the outline, adjust two or three headings, and save it as `02-research.md`. That file becomes the contract for everything downstream.

## Step Two: Research in Parallel, Not Sequence

For the research phase I run three separate conversations, each scoped to one question from the outline. I do not chain them. Chaining sounds efficient but produces a compounding problem: errors in step one propagate into step two, and by step three the model is confident about facts it invented in step one.

Each conversation gets the same `_context.md` plus one research question. I ask for sources, not summaries. Specifically: "List five credible sources for this claim. For each, give the author, publication, date, and one sentence on why it supports the claim." I then verify at least two of them myself by opening the actual page. I have caught hallucinated citations roughly a quarter of the time. That number has not improved much with newer models; it has just shifted from plausible-sounding fake sources to real-looking URLs that 404.

## Step Three: Draft with Constraints, Not Vibes

Drafting is where I see most people waste time. They paste the outline and say "write the article." The output is smooth and generic and needs heavy editing.

My prompt instead includes: the outline, the verified research, the target word count, the reading level, and two examples of prose I consider good. The examples matter more than people think. They calibrate tone faster than adjectives like "professional but warm." I limit each draft to 600 words per call. Longer outputs drift in the middle — the model starts strong, loses the thread around word 400, and finishes on autopilot. Splitting into chunks costs an extra two minutes of assembly and saves twenty minutes of editing.

I write each chunk to a separate file, then concatenate. The full draft goes into `03-draft-v1.md`.

## Step Four: The Feedback Loop

This is the step I almost skipped when I started. I run a separate conversation whose only job is critique. It never sees my positive instructions; it sees only the draft and the original brief. Its prompt:

> "You are an editor. Compare this draft to the brief. List three things that work and three specific, actionable problems. Do not rewrite."

The "do not rewrite" instruction is critical. If the model rewrites, I am tempted to accept its version wholesale, which defeats the point of having a human in the loop. I want diagnosis, not prescription. The three problems it finds are usually real — one is often a section that drifted from the outline, another is a claim I made stronger than the source supports.

I log the feedback in `04-feedback.md` and make the edits myself. This takes about thirty minutes for a 1,500-word piece. The model's critique would take me two hours to produce alone, so the trade is worth it even though I reject maybe a third of its suggestions as nitpicks.

## Step Five: Final Polish and a Sanity Check

Before finalizing I run one last pass with a different model than I used for drafting. Different model families have different blind spots, so a second opinion catches things the first missed. I ask: "Read this for rhythm, repetition, and any sentence that states the obvious. Quote the worst five lines." Quoting worst lines works better than asking for general impressions because it forces specificity. I fix what I agree with, leave what I do not, and ship.

## The Honest Limitation

Here is the trade-off nobody mentions: this workflow is slower than just asking a model to write the piece in one shot. For a short email or a quick internal note, the full pipeline is overkill and I do not use it. The five-step version pays off at roughly 1,000 words and above, or anywhere the cost of being wrong is high. Below that threshold, the overhead of managing files and context eats the savings. I tried forcing the full workflow on everything for a month and burned out on the ceremony. Now I have a gut rule: if I can hold the whole task in my head, I just write it. The workflow is for the things that do not fit.

The other limitation is that this requires me to stay honest about what I actually verified. The AI is fast and confident; my job is to be slow and skeptical. The workflow only works because I treat every model output as a draft from a capable but occasionally careless assistant, never as a finished product. When I have slipped on that discipline — accepting a smooth paragraph without checking its source — the errors have reached publication. That has happened twice. Both times the fix was not a better prompt; it was me paying closer attention. The workflow supports judgment; it does not replace it.

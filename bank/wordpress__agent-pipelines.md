# Agent pipelines

# Agent Pipelines: How I Chain Small AI Workers Into a Content Machine

I spent three months running a single large prompt through one model and wondering why my output kept drifting off-topic. The fix wasn't a better prompt. It was splitting the job into a pipeline of smaller agents, each with one job, passing structured handoffs between them.

## What an Agent Pipeline Actually Is

An agent pipeline is a sequence of specialized workers where the output of one becomes the input of the next. Instead of asking one model to research, outline, draft, edit, and format in a single pass, you assign each step to a focused agent with its own prompt, constraints, and (often) its own model.

The difference in quality is dramatic. A monolithic prompt tries to hold five goals in working memory at once. A pipeline lets each agent optimize for one.

## My Standard Four-Stage Pipeline

Here's the configuration I've settled on after roughly sixty iterations.

**Stage 1 — Researcher.** Input: a topic slug and a target audience. Output: a structured brief with five to seven key points, two to three cited sources, and a recommended angle. I use a cheaper, faster model here because the task is extraction, not creativity. The prompt forces JSON output so the next stage can parse it reliably.

**Stage 2 — Outliner.** Input: the research brief. Output: a headline, a one-sentence hook, three to five section headers with one-line descriptions, and a closing CTA. This agent runs on a mid-tier model. The constraint I enforce: no section may exceed a single theme, and the total outline must fit in under 200 words.

**Stage 3 — Drafter.** Input: the outline. Output: the full article in markdown. I give this agent a strict word-count target (usually 900–1,200 words) and a tone instruction. It does not research. It does not pick headlines. It writes to the outline. If it encounters a gap, it inserts a placeholder tag like `[NEEDS_SOURCE]` instead of hallucinating.

**Stage 4 — Editor.** Input: the draft. Output: the final post. This agent checks for repetition, trims filler, verifies that placeholder tags are resolved, and enforces a readability ceiling (I target grade 8 reading level). It also generates the meta description and slug.

## The Handoff Format

The thing that makes or breaks a pipeline is the contract between stages. I use a simple envelope:

```
{
  "stage": "researcher",
  "version": "1.2",
  "payload": { ... },
  "confidence": 0.0-1.0,
  "errors": []
}
```

Every agent must return valid JSON in this shape. If parsing fails, the pipeline halts and logs the raw output. I don't retry automatically — I review, because a parse failure usually means the prompt is ambiguous.

## Routing and Model Selection

I run a cost comparison monthly. The pattern I've found:

- Research: cheapest model that supports JSON mode. ~$0.002 per run.
- Outline: mid-tier. ~$0.008 per run.
- Draft: strongest model I can budget. ~$0.04 per run.
- Edit: mid-tier again. ~$0.008 per run.

Total per article: roughly six cents. Compare that to a single large-model pass at twelve cents with worse quality and I'll take the pipeline every time.

## Where Pipelines Break

Three failure modes I've hit repeatedly:

**1. Context loss between stages.** The drafter doesn't know *why* a point matters because the researcher's reasoning didn't survive the handoff. Fix: include a "rationale" field in every brief item, not just the claim.

**2. Cascading errors.** If the outliner misreads the brief, the drafter amplifies the mistake. Fix: add a validation gate between stages — a lightweight check that the outline references at least three points from the brief. If not, reject and re-run.

**3. Latency.** Four sequential calls add up. For batch work I parallelize where possible: the editor can start on section 1 while the drafter finishes section 4. This requires chunking the draft into sections, which adds plumbing but cuts end-to-end time by about a third.

## The Honest Trade-Off

Pipelines are more work to maintain than a single prompt. When I change one agent's prompt, I sometimes break downstream parsing. I've spent evenings debugging a JSON edge case that a monolithic prompt would have sidestepped entirely. If your volume is low — say, under ten articles a month — the overhead may not be worth it. The pipeline pays off when you're running dozens of jobs and need consistency more than you need simplicity.

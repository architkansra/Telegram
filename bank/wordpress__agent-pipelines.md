# Agent pipelines

# Building Agent Pipelines That Actually Ship Work

I spent three weeks last spring wiring together a five-agent content pipeline for a niche affiliate site, and the first version failed in a way that was embarrassing: the research agent would hallucinate a source, the writer agent would confidently cite it, and the editor agent would pass it along because none of them ever checked the other's work. The pipeline looked elegant on a whiteboard. In production it was a rumor machine.

This post is what I learned rebuilding it into something that reliably produces publishable drafts.

## What an agent pipeline actually is

An agent pipeline is a sequence of autonomous steps where each step is handled by an LLM-based agent with a specific role, and the output of one step becomes the input of the next. That sounds like a chain, but the useful kind has three properties that a simple chain doesn't:

1. **Each agent has a narrow job.** A research agent finds sources. A writer agent drafts. An editor agent checks claims. A formatter agent produces final markdown. When one agent tries to do two jobs, quality drops.
2. **There's a state object passed between steps.** Not just the text, but metadata: sources, confidence scores, revision counts, which model ran which step.
3. **There's a feedback loop.** The editor can send work back to the writer with specific objections. Without this, the pipeline is one-shot and the failure rate is brutal.

## The architecture I settled on

```
input topic
  -> researcher (finds 3-5 sources, returns URLs + quotes)
  -> writer (drafts article using only researcher's sources)
  -> fact-checker (verifies each claim against sources, flags unsupported)
  -> editor (structural pass, tone, SEO)
  -> formatter (final markdown, frontmatter)
```

Five agents. Each runs on a different model where it matters. Researcher and fact-checker run on a model with strong instruction-following. Writer runs on a model with better prose. Editor runs on whichever is cheapest but still coherent.

## The state object

This is the unglamorous part that matters most. I pass a JSON object through every step:

```json
{
  "topic": "best drip irrigation timers",
  "sources": [
    {"url": "...", "quote": "...", "relevance": 0.9}
  ],
  "draft": "...",
  "claims": [
    {"text": "...", "source_index": 2, "verified": true}
  ],
  "revisions": 1,
  "cost_usd": 0.42
}
```

The `claims` array is the killer feature. The fact-checker decomposes the draft into atomic claims and checks each one. If a claim has no supporting source, it gets flagged and the draft goes back to the writer with a list of specific sentences to fix. Vague feedback like "improve accuracy" produces nothing. Specific feedback like "the claim 'saves 40% water' has no source" produces a fix.

## Guardrails that actually work

A few things that took trial and error:

- **Hard cap on revisions: 3.** After three revision cycles, ship whatever exists or kill the piece. Without this, two agents can ping-pong forever on a sentence. I've seen pipelines burn 40 dollars on a single article arguing about a comma.
- **Cost ceiling per piece: 1.50 USD.** Tracked in the state object. If it hits the ceiling, the pipeline stops and queues the piece for human review. This single guardrail has saved me more money than any optimization.
- **Source whitelist.** The researcher is only allowed to cite domains I've pre-approved. This is crude but it kills the hallucinated-source problem entirely. Yes, it limits coverage. That's the trade-off.
- **Idempotent steps.** Every agent call is cached by input hash for 24 hours. If a step fails and I rerun, I don't pay twice. This matters more than you'd think when debugging.

## Where the pipeline breaks

The honest limitation: **agent pipelines are bad at judgment calls that require taste.** The editor agent can catch passive voice and overlong sentences. It cannot tell whether a piece is boring. It cannot tell whether an analogy is wrong in a subtle way. Every piece that ships from this pipeline gets a 90-second human read before publishing, and roughly one in four gets rewritten substantially by me. The pipeline turns 3 hours of writing into 20 minutes of editing. That's the real win, not full automation.

The second failure mode is error propagation. If the researcher returns a subtly wrong quote, the writer builds around it, the fact-checker checks against the wrong quote and passes it, and the error ships. The whitelist and quote-extraction step reduce this but don't eliminate it. Cross-checking sources against each other would help, but that doubles cost and I've chosen to keep a human in the loop instead.

## Numbers from real usage

Over the last few months of running this pipeline on a small content site:

- Average cost per published piece: 0.61 USD
- Human editing time per piece: 15-25 minutes
- Rejection rate (piece killed entirely): about 12%
- Pieces needing more than 3 revision cycles before a human killed them: 0, because the cap works

The pieces that get killed are almost always ones where the topic was genuinely thin, not ones where the pipeline broke. That tells me the pipeline is doing its job: it's surfacing bad ideas early rather than hiding them behind good prose.

## If you're starting from scratch

Don't build five agents. Start with two: a writer and an editor that can send work back. Get that loop working and stable. Then add a researcher that feeds the writer. Then add a fact-checker. Add the formatter last, since markdown formatting is the easiest thing to do by hand. Every agent you add multiplies the failure surface, so each one needs to earn its place by fixing a specific, measured problem.

And write your state schema before you write any agent code. The schema is the contract. If you start with prompts, you'll end up rewriting everything.

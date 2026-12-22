# Agent pipelines

# How I Chain AI Agents Into Pipelines That Actually Ship Work

I used to run agents one at a time. Open a chat, paste a prompt, copy the output, paste it somewhere else, run the next step manually. It worked for a week. Then the friction killed it. Every handoff was a context switch, and half the time I'd lose a piece of output in a browser tab.

The fix was pipelining: treating agents like stages in a build process, where the output of one becomes the input of the next, with no human in the middle unless something breaks.

## What an Agent Pipeline Actually Is

An agent pipeline is a sequence of specialized agents where each stage has one job and passes structured output to the next. Not one giant prompt that does everything. That's the common mistake. One giant prompt hallucinates, drifts, and produces mush. Small stages with narrow contracts produce reliable output.

Think of it like a factory line. Stage one gathers raw material. Stage two shapes it. Stage three checks it. Stage four packages it. Each station only knows its own operation.

## A Pipeline I Run Weekly

Here's a concrete one. It produces a draft brief from a topic. Four stages.

**Stage 1: Research agent.** Input: a topic string. Output: a JSON object with `sources` (list of URLs plus one-line summaries), `key_claims` (list of factual statements), and `gaps` (what the research didn't answer). I cap research at 8 sources. More than that and the next stage drowns.

**Stage 2: Outline agent.** Input: the JSON from stage 1. Output: a heading structure with a one-sentence purpose under each H2. I enforce a rule: no heading without a stated purpose. This kills filler sections.

**Stage 3: Draft agent.** Input: outline plus the `key_claims` array. Output: prose, with inline claim tags like `[claim-3]` so I can trace any sentence back to source material. This tagging is the single most useful thing in the whole pipeline. Without it, I can't fact-check efficiently.

**Stage 4: Critic agent.** Input: the draft. Output: a list of objections with severity scores 1-5. Anything scoring 4 or 5 blocks publication until I address it. The critic is instructed to be hostile. Polite critics are useless.

Total runtime: about 90 seconds. Manual version: 45 minutes and a worse product.

## The Contract Between Stages

The whole thing falls apart without strict contracts. Each stage must output only the agreed schema. No chatty preamble. No "Here is your outline:" wrapper. Just the structure.

I enforce this three ways:

1. A system prompt that says "Output only valid JSON matching this schema. No markdown fences. No commentary."
2. A JSON schema validator between stages. If validation fails, the pipeline halts and logs the raw output. It never passes garbage forward.
3. A retry with the validation error appended to the prompt. One retry. If it fails again, I get an alert and fix it by hand.

The validator is the unsung hero. Most pipeline failures I've debugged traced back to a stage that quietly output malformed structure and broke the next stage in a confusing way.

## Where Pipelines Break

Three failure modes I've hit repeatedly:

**Context bloat.** Early on I passed the entire conversation history forward. By stage three the prompt was 12,000 tokens and the model started ignoring instructions. Fix: each stage receives only what it needs. Research output goes forward, not the research conversation.

**Silent quality drift.** The critic agent started approving weak drafts after I changed its prompt slightly. I didn't notice for two weeks. Fix: I keep a holdout set of 15 drafts with known flaws and run the critic against them monthly. If it misses any, the prompt is broken.

**Cost creep.** My first version used the most capable model for every stage. Monthly bill: unpleasant. Research and outlining run fine on a mid-tier model. Only drafting and critique need the heavy model. That cut costs by roughly 60% with no quality drop on a blind comparison I ran on 40 samples.

## The Honest Limitation

Pipelines are great at consistent, repeatable, narrow tasks. They are bad at judgment calls that require taste. I tried pipelining headline selection once. Five agents, elaborate scoring rubric, weighted vote. The winner was technically optimal and boring. A human picks better headlines in 30 seconds. Now the pipeline drafts, I pick the headline.

That's the trade-off to accept. Agents extend your reach, they don't replace your taste. The pipeline gets you 90% of the way to shippable. The last 10% is where your taste and judgment live, and that part stays manual.

## Getting Started

Don't build a four-stage pipeline first. Build one stage that does one thing well. Validate its output against a schema. Then add a second stage that consumes it. Measure each addition against a real task before expanding. Most pipelines that fail fail because someone designed the whole thing on a whiteboard and never tested a single stage in isolation.

Start small. Contract strictly. Trust nothing a stage outputs until a validator says so.

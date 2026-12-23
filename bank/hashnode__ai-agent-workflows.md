# AI agent workflows

# How I Run Multi-Step Tasks Through AI Agents Without Losing Control

I spent about four months last year running a solo consulting practice where every deliverable passed through at least two AI agents before it reached a client. The setup saved me roughly twelve hours a week. It also broke twice in ways that could have embarrassed me, and I want to walk through what I actually learned.

## What I Mean by "Agent Workflow"

A single prompt to ChatGPT is a tool call. An agent workflow is a chain: one model produces something, a second model critiques or transforms it, and a third (or the first again) acts on that critique. I use three agents in practice:

1. **The Drafter** — produces the first version of whatever I need (a proposal, a data summary, a research brief).
2. **The Critic** — reads the Drafter's output against a checklist I wrote and returns structured feedback, not prose.
3. **The Executor** — takes approved content and formats it, emails it, or files it.

The Critic is the piece most people skip, and it's the one that matters most.

## My Actual Stack

- **Claude** (via API, `claude-3-5-sonnet-20241022` at the time I stabilized this) for the Drafter, because it handles long context without drifting.
- **GPT-4o** for the Critic, because I wanted a different model family grading the work. Same-family self-review misses blind spots.
- **A small Python script** (~90 lines) that orchestrates calls, enforces JSON output from the Critic, and routes failures back to the Drafter with the feedback attached.
- **Notion API** for storage, **SendGrid** for delivery.

I tried LangChain early on. It added abstraction I didn't need and made debugging harder when a step failed silently. I cut it out and wrote the orchestration by hand. That was the right call for my scale.

## The Checklist That Makes the Critic Useful

The Critic gets this system prompt (paraphrased):

> You are a reviewer. You will receive a document and a checklist. For each checklist item, output `pass`, `fail`, or `unclear` with a one-sentence reason. Output valid JSON only. Do not rewrite the document.

My checklist for client proposals has nine items:

1. Scope matches what the client asked for in the intake email.
2. Deliverables are countable (not "analysis" but "three-page summary").
3. Timeline has named milestones, not just a final date.
4. Pricing appears once, in one currency.
5. No invented statistics or citations.
6. Next step is a single clear action for the client.
7. Tone matches the client's formality level (I tag clients as formal/casual during intake).
8. No placeholder text like [INSERT].
9. Total length under 600 words unless client requested otherwise.

Nine items is the number I landed on after trimming from fourteen. Above ten, the Critic starts skipping items or returning vague `unclear` verdicts.

## The Loop That Actually Matters

Here's the flow that works for me:

```
intake email → Drafter (proposal v1) → Critic (JSON feedback)
→ if all pass: Executor sends
→ if any fail: Drafter revises with feedback → Critic again
→ max 3 loops, then it lands in my review queue
```

The three-loop cap is not arbitrary. In my logs, revisions that don't pass by loop three rarely pass by loop five; they usually expose a genuine ambiguity in the client's request that no agent can resolve. Those go to me.

I log every loop count. My average is 1.7 loops per proposal. About 12% hit the cap and need human judgment.

## The Two Failures

**Failure one: silent drift in the Drafter.** Early on, I noticed proposals getting slightly longer over time. The Drafter was "improving" by adding sections it thought were helpful. The Critic's length check caught it, but only because I had made length a checklist item. Lesson: if a property matters, make it an explicit check. "Looks good" is not a check.

**Failure two: the Executor sent a draft I hadn't approved.** A bug in my routing logic sent a v1 proposal out when the Critic returned `unclear` on an item I had treated as `fail`. I had conflated the two verdicts. I now treat `unclear` as `fail` by default. That cost me a follow-up email to a client and about an hour of awkwardness. Small in the scheme of things, but avoidable.

## What I Don't Automate

- **Anything with money in it beyond formatting.** Pricing decisions stay human. The agents can format a quote; they cannot set one.
- **Anything going to a new client's first email.** First impressions get a human pass. Returning clients with established tone get the full loop.
- **Legal or compliance language.** I paste it in verbatim from templates. No agent touches it.

## Honest Trade-off

The honest trade-off is latency versus reliability. My average proposal takes about 90 seconds end to end. A human-only version takes me 25 minutes. But when something breaks — a model outage, a malformed JSON response, a client email with an attachment the Drafter can't read — I lose more time debugging than I saved that week. I estimate the system is net-positive by about 8 hours a week, but only because I maintain it. If I stopped maintaining the scripts, it would rot within a month. This is not a "set it and forget it" system. It is a junior employee that needs supervision.

## If You're Starting Out

Start with one agent and one checklist. Add the second agent only when you have concrete examples of the first one failing in a way a different model would have caught. Add the third only when you're sending the same output to the same destination more than twice a week. I built all three in a weekend and spent the next three weeks fixing edge cases. Build slower.

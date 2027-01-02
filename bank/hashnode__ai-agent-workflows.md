# AI agent workflows

# I Built a 4-Step AI Agent Workflow That Actually Ships Work

Most agent demos I see online stop at "it wrote a thing." That's not a workflow. A workflow ships something into a system where a human reviews it, edits it, and publishes it. Here's the one I settled on after three failed iterations.

## The Problem I Was Solving

I needed a repeatable way to turn a rough idea into a first draft that was 70% done, not 10% done. The gap between those two numbers is where all the wasted hours live. My first attempt was a single prompt with a giant system message. It produced plausible text that ignored half my constraints. My second attempt chained five agents with no memory between them. Each one re-asked questions the previous one had already answered.

The version that stuck uses four agents with explicit handoffs and a shared scratchpad.

## The Four Agents

**1. Intake agent.** Takes my raw idea (usually 2-3 sentences) and produces a brief: target reader, one core claim, three supporting points, and what to explicitly avoid. I force it to output JSON so nothing drifts. Typical runtime: 4-6 seconds.

**2. Research agent.** Given the brief, it pulls 5-8 sources (I cap it; more than that and the draft becomes a citation salad). It summarizes each in 3 bullets and flags contradictions. This is the agent I watch most carefully — it hallucinates citations when I don't constrain it, so I require URLs and verify them in a later step.

**3. Draft agent.** Writes the first draft from the brief plus research summaries. I give it a word budget (usually 900-1200 words) and a structure: hook, three sections, close. It does not get to invent new claims. Anything not in the research summaries must be flagged with `[CHECK]`.

**4. Editor agent.** Tightens prose, cuts redundancy, and produces a diff-style list of changes. It also runs the checklist: Does every claim trace to research? Are `[CHECK]` flags resolved or escalated? Is the tone consistent?

## The Shared Scratchpad

The single biggest improvement was a shared markdown file — the scratchpad — that every agent reads and appends to. Without it, agent 3 re-derived what agent 1 decided. With it, agent 3 just reads the brief and research sections already written above its own working area.

I use a simple convention: each agent writes under a heading named after itself (`## Intake`, `## Research`, `## Draft`, `## Editor`) and never edits sections above its own. This is a soft rule, enforced by prompt, and it works about 90% of the time. The other 10% I catch in review.

## Handoff Mechanics

I don't use a framework. I use a Python script of about 120 lines that calls an API four times in sequence, passing the scratchpad string forward. Each call gets the full scratchpad so far as context. Total token cost per run: roughly 12,000-18,000 input tokens, 2,500-4,000 output tokens. At my provider's rates that's under $0.15 per draft. I ran the math because I was terrified it would be $3 a draft. It isn't.

## Where It Breaks

The research agent. Every workflow has a weak link, and mine is agent 2. When a topic is niche or the sources disagree, it either over-summarizes (losing nuance) or confidently invents a consensus that doesn't exist. My mitigation is manual: I spend 10 minutes checking its source list before the draft agent runs. If I skip that step, the draft looks fine and is subtly wrong, which is worse than obviously wrong.

## What I'd Change Next

I'd add a fifth agent — a fact-checker that runs after the editor and only verifies claims with URLs. I haven't built it because the manual 10-minute check has been "good enough," and good enough is the enemy of better. But I know it's the next piece.

## The Honest Limitation

This workflow produces a 70%-done draft. That remaining 30% — voice, judgment, the decision about what not to say — is mine. If you want 100% automation, you will get 100% of something, just not something you'll be proud to sign. The agents handle the parts I'm bad at (structure, completeness, consistency). I handle the parts they're bad at (taste). That split is the whole point.

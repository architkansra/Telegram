# AI agent workflows

# The 4-Step AI Agent Workflow I Run Before Any Client Deliverable

I spent three months treating AI agents like very fast interns. I'd give them a task, get output, then spend an hour fixing what they misunderstood. The bottleneck wasn't the model. It was the workflow around the model.

What changed things for me was treating each deliverable as a small pipeline with four stages instead of one prompt. The total time I spend with the agent is roughly 12 minutes per deliverable now, down from 45. Here's the exact loop.

## Stage 1: Scope Lock (90 seconds)

Before the agent sees anything, I write a four-line brief by hand:

- **Deliverable**: one sentence describing the final artifact
- **Inputs**: exact files, URLs, or data I'm feeding it
- **Constraints**: tone, length, format, forbidden topics
- **Definition of done**: the specific check that proves it's finished

That last line matters more than people think. Without it, the agent keeps producing "almost done" variations. With it, you get a stopping condition.

## Stage 2: Draft Agent (4-5 minutes)

I use a single agent with a system prompt that contains the brief, the inputs, and the definition of done. I tell it to produce a first draft and nothing else. No polish, no alternatives, no meta-commentary.

Two rules I enforce here:

1. One shot. I do not iterate inside this stage. If the draft is bad, I fix the brief and rerun.
2. Output goes into a separate file. I never mix the draft with my notes.

The biggest mistake I made early on was letting the agent suggest improvements while drafting. That turned every run into a negotiation. Separating "produce" from "improve" cut my iteration count roughly in half.

## Stage 3: Critic Agent (2-3 minutes)

This is a second agent with a completely different system prompt. Its only job is to find problems. I give it the draft, the original brief, and this instruction:

> You are a hostile reviewer. List the five most likely reasons a careful human would reject this. Do not suggest fixes. Do not rewrite. Score each issue 1-5 on severity.

I use a separate agent rather than the same one because a single agent that wrote the draft tends to defend it. A fresh agent with a narrow, adversarial mandate consistently finds gaps I miss. On average it surfaces 3 real issues per deliverable. About one in four runs surfaces an issue serious enough to send back to Stage 2.

## Stage 4: Human Gate (3-4 minutes)

I read the draft and the critic's list together. I make the fixes myself, not through the agent, unless the fix is mechanical. Then I run a final check against the definition of done and ship.

The reason I handle the fixes manually: edits made by the agent in response to critique tend to overcorrect. I've seen it rewrite whole sections to address one footnote. My own edits stay surgical.

## The Trade-off

This workflow is slower than a single prompt. A one-shot prompt takes 30 seconds. My loop takes 12 minutes. The honest comparison: one-shot output needs 45-60 minutes of human rework to be client-ready. The loop needs 3-4. The time savings live in Stage 4, not in the agent stages.

The limitation I'll be upfront about: this works for deliverables with a clear definition of done. For exploratory work where I don't know what "good" looks like yet, the critic agent becomes noise because there's no stable standard to measure against. For those tasks I still do a single exploratory prompt, accept the mess, and only switch to the pipeline once I've figured out what I actually want.

## Tools I Actually Use

- Two separate agent sessions, not one with role-switching
- Plain markdown files for the brief, draft, and critique
- A checklist template with the four stages pre-filled
- Version control on the brief so I can see which phrasing produced which draft

I kept the tooling deliberately boring. The leverage comes from the separation of roles, not from clever prompting. If you already have a working agent setup, you can implement this today by opening a second window and giving it permission to be mean.

# AI agents

# How I Actually Use AI Agents Day to Day (Without Losing Control)

I've been running autonomous agents on my own projects for about two years now, and the biggest lesson I learned early was this: an agent that does everything is an agent that breaks everything. The ones that actually earn their keep are narrow, boring, and heavily supervised.

Here's my current setup and what I've found actually works.

## The Stack

I run three agents, each with one job:

- **Inbox triage agent** — reads incoming emails, labels them (urgent / reply-needed / newsletter / spam), drafts responses for the reply-needed pile. I review every draft before sending. Never auto-send.
- **Research agent** — given a question, searches 5-10 sources, returns a structured summary with links. I use it for market research and competitor tracking.
- **Content scheduling agent** — takes approved drafts, formats them for three platforms, queues them at set times. This one touches the least sensitive data.

The research agent was the first one I built. It cost me three weekends of debugging before it stopped hallucinating sources. The fix was simple: I forced it to return raw URLs and snippets separately from its summary, then I spot-check 2-3 sources per report. That single change took accuracy from maybe 60% to around 90%.

## What I Actually Do Differently Now

Six months in, I realized my agents were spending tokens on work I could do in 30 seconds. So I added a gate: every task gets estimated token cost and time-to-human. If the human could do it in under 60 seconds, the agent skips it and logs it as "manual." That cut my API bill roughly in half.

I also stopped giving agents write access to anything irreversible. They can draft, propose, stage — but a human presses the button. The one exception is the scheduling agent, which posts to a sandbox account first. If the sandbox looks right for 48 hours, I promote it.

## The Honest Limitation

Agents are terrible at taste. They'll produce technically correct output that's subtly wrong for context — an email that's polite but misses the actual point, a summary that's accurate but misses the angle that matters. I still review everything. The agents save me time on mechanical work; they don't save me from thinking. Anyone selling you full autonomy is selling you a very expensive mistake.

## If You're Starting

Start with one agent, one narrow task, read-only access to your data. Measure how many errors you catch in a week. If you're catching fewer than 2-3, the task is probably too simple to bother automating. If you're catching more than 10, your prompt or tools need work, not more autonomy.

The agents that stick are the ones that remove friction without removing judgment. That's the bar I hold mine to.

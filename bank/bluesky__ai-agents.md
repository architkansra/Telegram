# AI agents

# What actually makes an AI agent useful (and what doesn't)

I've wired up a handful of AI agents for boring recurring tasks — inbox triage, invoice parsing, lead enrichment. The ones that stuck share three traits:

1. **A single, narrow job.** "Summarize this thread and draft a reply" beats "handle my communications."
2. **A hard stop.** Max 3 tool calls, then it hands off to me. Unbounded agents drift.
3. **A log.** Every run writes what it did and why. When it fails, the log is the only reason I can fix it.

The trade-off: a narrow agent needs real setup. I spent about 4 hours writing eval cases before trusting one for client work. The payoff was fewer than 2 corrections per week after that.

What hasn't worked: agents asked to "decide." Judgment tasks need a human in the loop; agents are better at execution than choice.

That's the whole game for me — pick the boring, repeatable stuff, bound it tightly, log everything.

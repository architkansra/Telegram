# AI agents

# What Actually Breaks When You Run AI Agents in Production

I've shipped about a dozen agent workflows over the last year — research agents, email triage agents, a coding agent that opens PRs. The demos always look magical. Production always humbles me.

The single biggest killer isn't model quality. It's state. An agent that can't reliably remember what it already did will redo work, contradict itself, or loop. I now treat every agent like a state machine first and a language model second.

My current minimal stack:

- A task queue (Redis-backed, 3 retries with exponential backoff) so a failed step doesn't kill the whole run.
- A scratchpad file per run — plain markdown, appended to after every tool call. The model re-reads it before each decision. This cut my hallucinated "I already checked that" errors by roughly 80%.
- Idempotent tools. If `search_docs` can be safely re-run, great. If `send_email` can't, it goes behind a human-approval gate. No exceptions.
- A hard step cap (usually 15) and a token budget. When either trips, the agent writes a summary and stops instead of thrashing.

The honest trade-off: this makes agents slower and more boring. A slick demo agent finishes in 8 seconds. My production version takes 40-90 seconds because it checkpoints and verifies. I'd rather have a boring agent that finishes than a fast one that sends the wrong email twice.

One more thing I got wrong initially: I tried to make one general-purpose agent do everything. Splitting into narrow specialists (one agent per domain, each with 3-5 tools max) made debugging 10x easier and cut tool-call errors roughly in half.

If you're building your first agent, start with the state machine, not the prompt.

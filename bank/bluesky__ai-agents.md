# AI agents

# One AI agent that actually does work, and what it cost me to ship

I built an agent to handle inbound support tickets. Not a chatbot that answers questions — one that reads the ticket, checks our docs, drafts a reply, and posts it to a queue for human approval.

Stack: Claude API with tool use, a Python orchestrator of about 400 lines, and three tools — search docs (vector store, 12k chunks), lookup account (read-only DB query), and draft reply (writes to a queue table).

The honest numbers: it resolves roughly 60% of tickets without a human touching them. The other 40% it escalates with a summary. Average cost per ticket is about $0.04 in API calls. Time saved is roughly 90 minutes a day for a team of three.

The single change that mattered most: I gave it a "refuse" tool. When it isn't sure, it calls refuse instead of guessing. That cut bad replies from about 12% to under 2%.

Trade-off: it's slower than a pure chatbot. Each ticket takes 4 to 8 seconds and sometimes several tool calls. For users who only want a fast answer, that latency stings. I accepted it because accuracy mattered more than speed for support.

Limitation: it still hallucinates on edge cases. Anything involving billing or refunds now goes straight to humans, no exceptions.

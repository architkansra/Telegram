# AI agents

# What I Actually Build When I Say "AI Agent"

I spent three weeks last year building a "simple" AI agent and learned it's not that simple. Here's what worked.

An agent is just a loop: observe, think, act, repeat. The simplest useful version I run is a research agent that takes a question, searches the web three times with refined queries, extracts the five most relevant passages, and writes a one-page brief. That's it. No fancy frameworks.

My stack: Claude for reasoning, Tavily for search, a basic Python loop with ten iterations max. The cap matters — without it, one bad prompt burned through $40 of API calls in a weekend.

Three things made the difference. First, explicit stopping rules. Second, a scratchpad file the agent writes to so context doesn't bloat. Third, human approval before any external action.

The honest trade-off: agents are great at exploration, terrible at precision. If a wrong answer costs money or trust, keep a human in the loop.

# AI agents

# A 3-step AI agent workflow I actually use

I run a planner → executor → reviewer loop: Claude writes a 6-item plan, a Python worker calls 3 tools (search, SQLite read, email draft), then a rules check rejects anything missing citation, price, or owner. It cut manual triage from 45 tickets to 14, but adds about 25 seconds per ticket. Trade-off: a bad tool result can look like a good answer, so I log every tool call and sample 10 outputs per batch.

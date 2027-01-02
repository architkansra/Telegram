# AI agents

# AI Agents: My 3-Step Setup

I build agents with one job. 1) JSON schema for every tool call. 2) Cap loops at 4 and log calls in SQLite. 3) Run 20 fixed tests. Stack: Python, OpenAI functions, Pydantic. Trade-off: validation adds ~120 ms per call, and the agent stays boring outside allowed tools.

# AI agents

# What I learned building an AI agent that actually finished tasks

I spent three months building an AI agent for automating parts of my research workflow. Here's what worked, what didn't, and the one trade-off I'd weigh before starting.

**The setup:** I gave an LLM access to three tools — a web search API, a file reader, and a note-taking endpoint. The loop was simple: think, act, observe, repeat. Classic ReAct pattern. I capped it at 8 steps per task to prevent runaway loops.

**What worked:**
- Breaking tasks into explicit sub-goals in the system prompt ("First gather sources, then summarize, then save"). Vague goals produced vague behavior.
- Returning structured tool results instead of raw HTML. Cleaning happened in code, not by the model.
- A "stop condition" checklist: the agent had to state when it believed the task was done and why. This cut hallucinated completion claims by roughly half.

**What failed:**
- Letting the agent choose which tool to use without guardrails. It would search when it should read a file, burning tokens and time.
- No memory between runs. Each session started from zero, so recurring tasks repeated the same exploration.

**The honest trade-off:** Agents are slower and more expensive than direct prompting for single-step tasks, and they shine only when the path to the answer isn't known upfront. If you can write the steps yourself, do. If the steps depend on what you find, an agent earns its keep.

One limitation I still haven't solved: error recovery. When a tool returns unexpected data, the agent often retries the same call instead of adapting. I mitigated this by adding a rule — "if a tool fails twice, try a different approach" — but it's a patch, not a fix.

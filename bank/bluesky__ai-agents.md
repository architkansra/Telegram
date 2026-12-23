# AI agents

# How I run a 3-agent content pipeline for about $40 a month

I spent six weeks testing agent setups before settling on one I actually trust. Here's the working version.

The setup: three agents, each with one job. Agent 1 researches a topic and returns 5 ranked angles with sources. Agent 2 drafts a 900-word post from the chosen angle. Agent 3 edits for tone, checks claims, and flags anything it can't verify.

Tools: I use LangGraph for orchestration, Claude Sonnet for drafting and editing, and the Perplexity API for research. Total API cost runs about $38–42 per month at roughly 12 posts per week.

The rules that made it reliable:

- Each agent gets a strict output schema (JSON, validated with Pydantic). No free-form text between agents.
- Agent 3 is never allowed to publish. It only returns a pass/fail plus a list of fixes. A human approves.
- Retry cap of 2 on any failed validation, then route to a human queue instead of looping.

The limitation: agents drift. After about 40 runs, Agent 2 started padding intros. I fixed it by adding a 120-word intro cap and a "no throat-clearing" rule in the system prompt. It creeps back every few weeks, so I re-check the prompt on a monthly cycle.

If you're starting: build the smallest agent first (research), get its output schema right, then chain. Don't build all three at once.

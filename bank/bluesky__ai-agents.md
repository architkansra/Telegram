# AI agents

# How I Actually Ship AI Agents (Without Letting Them Run Wild)

I run a small automation shop, and the agents that survive production are never the clever ones—they’re the boring ones with guardrails.

My default stack: Python, LangGraph, and four tools only—web search, calculator, Postgres read, and email draft. I cap every run at 8 steps and 3 tool calls per step. Before anything writes to a database or sends an email, the agent pauses for human approval. I log every intermediate thought to a plain text file I can read like a transcript.

The workflow I reuse: define one narrow job, write the tool schema before the prompt, add a “done / stuck / ask human” exit condition, then run 20 adversarial test cases by hand. If it passes 17, I ship a beta to one client and watch it for a week.

The trade-off is speed. A guarded agent costs me about $0.12 per task instead of $0.02 for a single LLM call, and it takes 3x longer. But an unguarded agent that books the wrong meeting or emails the wrong list costs more than money—it costs trust. I’d rather have a slower agent I can read like a book than a fast one I have to babysit.

# AI agents

# AI agents: the boring parts that actually matter

I've built a handful of AI agents that do real work — invoice chasing, lead triage, document drafting. The ones that survived share three traits:

1. **Narrow scope.** One job, one tool set. "Do everything" agents fall apart around step four.
2. **Explicit stop conditions.** Cap tool calls (I use five), retry once, then escalate to a human. Without this they loop and burn tokens.
3. **A dry-run log.** Every planned action written to a file before execution. Reviewing that log regularly caught six bad automations for me.

Stack I actually use: LangGraph for state, Pydantic for structured outputs, a plain SQLite queue. No framework-of-the-week.

The honest trade-off: agents save me roughly six hours a week, but they need regular babysitting. They are not fire-and-forget. If you won't review the logs, don't ship one.

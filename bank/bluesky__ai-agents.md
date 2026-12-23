# AI agents

# AI Agents: A Small, Honest Production Setup

**Post 1**
I run a small AI agent that triages support tickets. Stack: LangGraph + GPT-4o, ~$12/mo in API costs, handles ~40 tickets/day. It classifies, drafts a reply, and escalates anything below 0.8 confidence.

**Post 2**
Setup took one weekend: 3 nodes (classify → draft → review), a Postgres checkpointer for state, and a Slack webhook for escalations. Biggest win: I stopped manually sorting tickets after dinner.

**Post 3**
Honest trade-off: it still hallucinates on ambiguous refund requests. I review 1 in 5 outputs, and the review loop itself is where most of my time goes now.

**Post 4**
If you're building one: start with the smallest loop that saves you 30 min/week. Add tools only after the core loop is boring.

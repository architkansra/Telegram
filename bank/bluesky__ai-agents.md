# AI agents

# Building AI agents that actually finish the job

I've spent the last year running agents in production for data extraction, support triage, and code review. The ones that survive share three traits: narrow scope, a small tool budget, and a hard stop condition.

**Scope.** One task, defined input and output. Not "handle our support." Instead "classify incoming tickets into 8 categories and draft a reply for the top 3." Narrow scope makes failure modes enumerable instead of infinite.

**Tool budget.** I cap agents at 3–5 tools. Web search, one database query, one write action. When I jumped from 4 to 9 tools in a test, classification accuracy dropped 18% — the model spent cycles choosing instead of executing.

**Stop condition.** Max steps (I use 8), max tokens (4000), or a confidence threshold. Without this, agents loop forever on ambiguous tasks. I burned $140 in API calls on one runaway agent before adding limits.

**The trade-off:** narrow agents are boring and need orchestration glue. But they're debuggable. A monolithic "do everything" agent that fails is a black box you can't reason about.

One honest limitation: agents still hallucinate tool arguments. I validate every output before acting. It adds latency, but it's saved me from embarrassing writes more than once.

# Agent pipelines

# Building Agent Pipelines That Last

I’ve spent years refining how autonomous agents hand off tasks without breaking context. What started as a need to offload repetitive research and data entry led me to a four-stage pipeline that’s remained functional across platform shifts and tool updates.

The first stage is intake. I use a simple webhook trigger that pulls new URLs or CSV rows into a holding queue. In practice, this means I set up a single endpoint that accepts a JSON payload, validates the schema, and drops the record into a lightweight database. The number I track here is under 200 milliseconds latency; if it creeps higher, the downstream agents start timing out.

Stage two is enrichment. Instead of hardcoding API calls, I route each record through a modular agent that checks for missing fields. I rely on a combination of a cached lookup service and a fallback LLM call. The concrete number I’ve settled on is a 70/30 split: 70% of records resolve from cache in under 50ms, the remaining 30% hit the model, which adds about 2 seconds but keeps accuracy above 95%.

Stage three is decision. Here, the agent evaluates whether the enriched data meets a predefined threshold. I use a rules engine expressed in a simple YAML format, so the logic lives as text rather than brittle code. If the condition passes, the record moves to a processing queue; if not, it’s flagged for manual review. The trade-off is clear: the rules engine is easy to update, but it can’t handle nuanced context the way a larger model can.

Stage four is output. I push the final result to a destination—typically a spreadsheet, a CRM field, or a markdown file committed to a repo. I’ve automated the commit step with a git wrapper that tags each run with a hash, so I can trace any output back to the exact input record and agent version that produced it.

The one honest limitation I’ve hit is that pipelines this structured tend to freeze when the source data changes shape unexpectedly. A field renamed or a new required column added downstream can cascade failures through the whole chain. My workaround is to keep the validation step intentionally loose at the entry point, accepting that some downstream cleanup will always be needed, and documenting the exact point where the pipeline assumes a certain data shape.

If you’re starting from scratch, I’d recommend building the webhook and validation layer first, then iterating the enrichment and decision stages. The goal isn’t a perfect, self-healing system—it’s one that’s transparent, replaceable, and cheap enough to rebuild when the environment shifts.

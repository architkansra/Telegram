# Agent pipelines

# How I Build Agent Pipelines That Don't Collapse After Step Three

The first agent pipeline I shipped looked elegant on a whiteboard: a planner agent, a researcher agent, a writer agent, a reviewer agent, all passing structured JSON between them. Within forty-eight hours of running it in production, the reviewer was critiquing text the writer never produced, the researcher had quietly fabricated three sources, and the whole thing cost nine dollars per run. The pipeline didn't fail loudly. It failed politely, which is worse.

Since then I've rebuilt that pipeline four times, and the version running now is boring in the best way. Here's what actually keeps multi-agent systems from drifting.

## The shape that works for me

I treat a pipeline as a directed graph where each node has exactly one job and one output schema. Not "the writer writes and also fixes typos." One job. The schema is a Pydantic model or a JSON Schema file checked into the repo, and the next node refuses to run if the upstream output doesn't validate against it.

Concretely, my content pipeline has five nodes:

1. **Brief normalizer** — takes a raw topic string and returns a `Brief` object: `audience`, `angle`, `length_target`, `must_include[]`, `must_avoid[]`.
2. **Source gatherer** — returns `Source[]` with `url`, `title`, `quote`, `relevance_score`.
3. **Outline writer** — returns `Outline` with `sections[]`, each containing `heading`, `key_points[]`, `assigned_sources[]`.
4. **Drafter** — returns `Draft` with `markdown`, `word_count`, `sources_used[]`.
5. **Editor** — returns `Edit` with `revised_markdown`, `changes[]`, `flagged_claims[]`.

Five nodes, five schemas, zero ambiguity about what crosses each boundary.

## The three rules that stopped the rot

**Rule one: no agent talks to an agent.** Agents only talk to code. Each node is wrapped in a function that validates input, calls the model, validates output, and logs. The "pipeline" is just a Python function with sequential calls and one `try/except` per step. I tried frameworks that let agents message each other directly and spent more time debugging message queues than content. Flat code is debuggable; agent-to-agent chatter is not.

**Rule two: every node gets a budget.** Each call has a `max_tokens` cap and a retry limit of two. If a node fails twice, the pipeline halts and writes a failure record to a `runs/` directory with the full prompt and response saved. No silent fallback to "best effort." The cost ceiling per run is about forty cents, and I check it weekly by reading the cost column in my run logs. When a run exceeds that, I look at which node ballooned and tighten its prompt.

**Rule three: the editor is the only node allowed to see the full document.** This was the fix for the polite-failure problem. When every agent sees everything, they start "helping" with each other's work and the boundaries dissolve. Restricting context per node — the gatherer sees only the brief, the drafter sees only the outline and assigned sources — forces each step to do its actual job. Token counts drop about thirty percent too, which is not the point but is nice.

## The honest trade-off

The rigidity costs me flexibility. When I want to add a "tone adjuster" step, it's not a config change — it's a new schema, a new validation function, prompt tuning, and a new failure mode to monitor. For pipelines I expect to run fewer than a few hundred times, I sometimes skip the multi-agent structure entirely and do it in one well-prompted call with a strong system prompt and a JSON mode output. A single call with `gpt-4` and a detailed schema gets me eighty percent of the quality at ten percent of the complexity. I only build the full pipeline when the task genuinely has separable concerns and I need to inspect or retry individual steps.

## Concrete starting point

If you're building your first one, start with three nodes: normalizer, worker, checker. Use whatever model you already have an API key for. Write the schemas first, before any prompts — if you can't describe the contract between two steps in twenty lines of code, you don't understand the task yet. Add logging on day one, not after the first incident. And set a cost alert at your provider before you write a single prompt; a runaway retry loop at two in the morning is the kind of lesson you only need once.

The pipeline I have now isn't impressive. It's just one that I trust, which turns out to be the harder thing to build.

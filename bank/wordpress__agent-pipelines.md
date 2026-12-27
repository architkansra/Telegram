# Agent pipelines

# Agent Pipelines: How I Turn Messy Requests Into Repeatable Work

I stopped asking one agent to do everything in a single prompt. The results were inconsistent: skipped steps, invented facts, and tool calls in the wrong order. A pipeline fixes that by splitting the work into narrow stages, each with one job and a strict output shape.

My default pipeline has five stages: intake, planner, executor, verifier, and delivery. Intake cleans the request and extracts the goal, audience, constraints, and source material. Planner turns that into a numbered task list with tool choices. Executor runs the tools and writes intermediate results. Verifier checks the result against the original goal and a checklist. Delivery formats the final output and stores the run log.

A concrete example: I use this for turning a rough product brief into a listing draft. Intake pulls out price, dimensions, materials, and target buyer. Planner emits a JSON plan with exactly four tasks: research comparable listings, draft title options, write bullet benefits, and flag missing compliance claims. Executor performs those tasks in order and saves each output under a run ID. Verifier compares the draft against the brief and rejects it if any required field is missing. Delivery then returns the approved draft plus a list of unresolved questions.

The guardrails matter more than the model. I use a tool allowlist, so a stage can only call tools it needs. Every planner output must match a small schema: `goal`, `tasks`, `success_checks`, and `budget`. I cap each run at five tool calls, two retries per failed step, and a spend limit of $0.30. If a stage fails twice, the pipeline stops and returns a handoff note instead of guessing. Each run writes a plain-text log with inputs, tool outputs, verifier verdict, and final delivery, which makes debugging a 20-minute task instead of a weekend.

One honest trade-off: pipelines add latency and moving parts. A simple request that a single prompt could handle in eight seconds may take 45 to 90 seconds through five stages. For low-stakes, low-complexity work, I still use a direct prompt. For anything that affects money, clients, or published content, the extra structure pays for itself.

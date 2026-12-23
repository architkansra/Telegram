# AI agent workflows

# The 4-Agent Workflow I Use to Ship Small Features Without Burning a Weekend

I wasted three months running a single agent through an entire feature. Plan, code, review, tests — all in one long prompt, all in one context window. The agent would drift by step four, confidently delete a migration I needed, and I'd spend Saturday undoing it. The fix wasn't a better model. It was splitting the work into four small agents, each with one job and a handoff contract.

Here's the workflow, the exact prompts, and the failure mode I hit first.

## The four roles

1. **Planner** — reads the ticket and repo, outputs a plan. No code.
2. **Implementer** — takes the plan, writes code, runs the build.
3. **Reviewer** — reads the diff, finds bugs, security issues, style drift. No code edits.
4. **Tester** — writes or updates tests for the diff, runs them, reports failures.

Each agent gets a fresh context. That's the whole point. The Planner's context never sees the Implementer's half-finished code, so it can't rationalize bad decisions into the plan.

## The handoff contract

This matters more than the prompts. I pass a single JSON file between agents:

```json
{
  "ticket": "Add CSV export to /reports",
  "files_changed": ["src/reports/export.ts", "src/reports/index.ts"],
  "plan_summary": "Add exportCsv function, wire to route, add auth check",
  "open_questions": ["Should empty reports return 204 or empty CSV?"],
  "tests_to_run": ["reports/export.test.ts"]
}
```

The Implementer writes this after coding. The Reviewer reads it instead of re-reading the whole diff. In my

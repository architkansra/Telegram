# AI agents

# The 3-Tool Agent Stack I Actually Run Daily

I stopped chasing "agent frameworks" six months ago and went back to three tools. Here's the setup, with the honest downside at the end.

## The stack

**1. A planner that only plans.**
I use a separate prompt (not a tool call) that takes a goal and returns a numbered task list with success criteria for each step. No execution. This sounds obvious but it's the single biggest accuracy improvement I made. When the model both plans and executes in one shot, it skips checks.

**2. A runner with a strict allowlist.**
My execution agent can call exactly four functions: read_file, write_file, run_shell (sandboxed), and fetch_url. That's it. No "do whatever you think is best." Every other capability is a deliberate addition, not a default.

**3. A verifier that re-reads the output.**
After every run, a third agent (different system prompt, lower temperature) checks the result against the original success criteria. Catches about 1 in 6 failures the runner missed. Costs me an extra $0.03 per task. Worth it.

## The honest trade-off

This setup is slower and more expensive than a single "do everything" agent. A one-shot agent finishes in 4 seconds. My pipeline takes 20-40 seconds and roughly 3x the tokens. I accept that because my error rate dropped from "noticeable" to "rare."

The catch: for trivial tasks (rename a file, summarize a paragraph), the overhead is absurd. I keep a separate one-shot path for those. If you build this, build the escape hatch on day one or you'll resent the pipeline within a week.

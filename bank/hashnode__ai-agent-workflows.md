# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that was supposed to automate our code review pipeline. The architecture looked beautiful on the whiteboard: a planner agent, a researcher agent, a coder agent, and a reviewer agent, all orchestrated by a central coordinator. In production, it hallucinated file paths, got stuck in infinite loops, and once tried to refactor a 40,000-line monolith in a single pass.

Here's what I learned building agent workflows that actually deliver.

## The Architecture That Works

**Single-purpose agents with explicit handoffs.** Not "smart" agents that reason about everything. Each agent does one thing well and passes structured output to the next.

```
Planner → [JSON spec] → Researcher → [Context bundle] → Coder → [Diff] → Reviewer → [Pass/Fail + notes]
```

The planner receives a GitHub issue and outputs a JSON spec with: target files, acceptance criteria, test requirements, and risk flags. No natural language ambiguity. The researcher takes that spec, pulls relevant code using ripgrep and LSP queries, and returns a context bundle—file excerpts, dependency graphs, type signatures. The coder receives the bundle and produces a unified diff. The reviewer runs the diff through our test suite, static analysis, and a focused LLM prompt checking for the acceptance criteria.

Each step is a separate process with a timeout and a retry policy. If the coder fails three times, the spec goes back to the planner with the error logs attached.

## Tools That Earned Their Keep

**LangGraph** for orchestration. It's not magic—just a state machine with checkpointing—but the checkpointing lets me resume a failed run at the exact step where it died, with full context. I've restarted 47-minute runs at minute 43 because the reviewer timed out on a flaky integration test.

**Instructor** (Python) for structured outputs. Every agent returns a Pydantic model. The planner returns `PlanSpec`, the researcher returns `ContextBundle`, the coder returns `DiffSet`. Validation failures bubble up immediately instead of poisoning downstream steps.

**Git worktrees** for isolation. Each agent run gets its own worktree. The coder applies its diff there, the reviewer runs tests there. No contamination of the main working directory. Cleanup is a cron job that nukes worktrees older than 24 hours.

**sqlite-vec** for the researcher's memory. It embeds code chunks (using nomic-embed-text, 768 dimensions) and stores them alongside file paths and symbols. The researcher queries "show me all usages of `PaymentProcessor.charge`" and gets precise results without re-scanning the repo every run. Costs about $0.003 per query at current embedding prices.

## Numbers From Production

- **Average end-to-end latency:** 8 minutes for a typical feature (new endpoint + tests + docs)
- **First-pass success rate:** 67% (reviewer passes on first diff)
- **Cost per completed task:** $0.23 (GPT-4o for planner/coder, Haiku for researcher/reviewer)
- **Human intervention rate:** 12% (mostly ambiguous specs or novel patterns)
- **False positive rate on reviewer:** 3% (approves broken code)

The 67% first-pass rate sounds low until you realize the alternative was a senior engineer spending 45 minutes on the same task. At $0.23 vs ~$75 loaded cost, the economics work even with retries.

## The Honest Limitation

**Agents cannot design.** They implement. If the planner spec says "add caching to the user service," the coder will add Redis calls everywhere—including the read path that serves 90% of traffic and doesn't need caching. The reviewer catches the performance regression because we have a load test in the suite, but the cycle burns 3-4 extra runs.

I tried adding a "designer" agent that proposes architecture options. It produced plausible-sounding but subtly wrong trade-off analyses. The cost of a human architect reviewing those proposals exceeded the cost of just having the architect write the spec directly.

Now our workflow: human writes the spec (15 minutes), agents execute (8 minutes), human merges (2 minutes). The agents replaced the implementation grind, not the judgment calls.

## What I'd Do Differently

Start with a **single agent + tools**, not a swarm. My first working version was one agent with `read_file`, `write_file`, `run_tests`, `grep` tools. It handled 40% of tasks. I added the researcher agent when context window limits bit me on large repos. I added the planner when specs became ambiguous. I added the reviewer when I couldn't trust the coder's self-assessment.

Each agent earned its existence by solving a measured bottleneck. The whiteboard architecture solved zero bottlenecks because it was designed for problems I imagined, not problems I measured.

## Starter Template

If you want to try this, clone this structure:

```
workflow/
├── agents/
│   ├── planner.py      # Issue → PlanSpec
│   ├── researcher.py   # PlanSpec → ContextBundle
│   ├── coder.py        # ContextBundle → DiffSet
│   └── reviewer.py     # DiffSet → ReviewResult
├── models.py           # All Pydantic models
├── orchestrator.py     # LangGraph state machine
├── tools/
│   ├── git_ops.py      # worktree management
│   ├── code_search.py  # ripgrep + LSP wrapper
│   └── test_runner.py  # pytest + coverage
└── config.yaml         # timeouts, retries, model assignments
```

Run `python -m workflow.orchestrator --issue 1234` and watch the logs. Add agents only when the logs show a specific failure mode repeating.

The best agent workflow isn't the one with the most agents. It's the one with the fewest agents that still gets your PRs merged.

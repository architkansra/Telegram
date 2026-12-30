# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that was supposed to automate our content pipeline. The architecture looked beautiful on the whiteboard: a planner agent, a researcher agent, a writer agent, and a reviewer agent passing structured JSON between them. In production, it hallucinated citations 40% of the time and got stuck in infinite loops when the researcher returned empty results.

Here's what I rebuilt, and what actually works.

## The Architecture That Survived Production

**Three agents, not five.** Every additional agent adds a failure mode. My current pipeline:

1. **Orchestrator** — receives the task, breaks it into steps, manages state
2. **Executor** — runs the actual work (API calls, file ops, code execution)
3. **Validator** — checks output against criteria, returns pass/fail + specific issues

That's it. The orchestrator holds the plan in a SQLite database with a `status` column (`pending` | `running` | `done` | `failed` | `retrying`). Each step gets a `retry_count` capped at 3. When validation fails, the orchestrator feeds the validator's feedback back to the executor with the original context — not a new prompt, the *exact same context* plus the error message.

## Concrete Tool Choices

**State management:** SQLite with `sqlite-utils` CLI for inspection. I tried Redis, Postgres, and in-memory dicts. SQLite wins for debuggability — I can `SELECT * FROM steps WHERE status='failed'` and see exactly what happened. The database file travels with the project. No infra.

**Inter-agent communication:** JSON over stdout/stdin. Each agent is a standalone Python script. The orchestrator spawns subprocesses. This means I can run any agent manually for debugging: `python executor.py '{"task": "summarize", "input": "..."}'`. No message broker, no serialization surprises.

**Validation:** JSON Schema + a small LLM call for semantic checks. The schema catches structure errors (missing fields, wrong types) before the expensive LLM call. The LLM validator only sees the output and a rubric — "Does this summary capture the main argument? Score 1-5." Returns structured JSON: `{"score": 4, "issues": ["missed the counterargument in paragraph 3"]}`.

**Model routing:** I route by task complexity. `gpt-4o-mini` for extraction and classification (~$0.15/1M tokens). `gpt-4o` for planning and validation (~$5/1M tokens). `claude-3.5-sonnet` for code generation. Hardcoded in a `MODEL_MAP` dict. No dynamic routing logic — that's a debugging nightmare.

## A Real Workflow: Technical Blog Post Generation

Input: a GitHub PR URL.

**Step 1 — Orchestrator plans:**
```json
[
  {"id": "fetch_pr", "tool": "github_api", "args": {"url": "..."}},
  {"id": "extract_changes", "tool": "diff_parser", "args": {"depends_on": "fetch_pr"}},
  {"id": "draft_outline", "tool": "llm", "args": {"prompt": "outline_prompt", "depends_on": "extract_changes"}},
  {"id": "write_sections", "tool": "llm", "args": {"prompt": "section_prompt", "depends_on": "draft_outline", "parallel": true}},
  {"id": "assemble", "tool": "markdown_joiner", "args": {"depends_on": "write_sections"}},
  {"id": "validate", "tool": "validator", "args": {"rubric": "blog_rubric", "depends_on": "assemble"}}
]
```

**Step 2 — Executor runs each step.** The diff parser is deterministic code (zero LLM cost). The outline and section prompts are versioned in a `prompts/` directory — `outline_v3.txt`, `section_v2.txt`. When I tweak a prompt, I bump the version. The orchestrator logs which version ran.

**Step 3 — Validator scores the draft.** Rubric checks: technical accuracy (does the code compile?), completeness (all changed files covered?), tone (conversational but precise). Score < 4 triggers retry with the validator's issues appended to the section prompt.

**Step 4 — Output.** Final markdown written to `output/{pr_number}.md`. Metadata (model used, token count, duration, validator score) logged to the SQLite DB.

Average run: 2 minutes 40 seconds. Cost: ~$0.12. Success rate (validator score ≥ 4 on first pass): 78%. Retries handle the rest.

## The Honest Limitation

**This architecture fails on open-ended exploration.** If the task is "research the best vector database for our use case," the planner can't decompose it into discrete steps upfront because the steps *depend on what you discover*. I've tried recursive planning (planner calls itself), but the error compounds — a bad sub-plan produces garbage that the validator can't distinguish from "hard problem."

For exploration tasks, I fall back to a single agent with a tool loop (search, read, think, search again) and a hard step limit (15). It's slower, more expensive, and less predictable. But the multi-agent pipeline simply doesn't work there.

## What I'd Tell My Past Self

- **Start with one agent.** Add a second only when you have a measurable bottleneck (cost, latency, quality) that a specialized agent solves.
- **Version your prompts like code.** Git history on prompts has saved me more than once.
- **Make every agent runnable from CLI.** If you can't debug it manually, you don't understand it.
- **Log everything to a local DB.** The first time you ask "why did this fail?" you'll be glad you did.
- **Accept that some problems need a human in the loop.** My validator flags low-confidence outputs for review. That 22% retry rate? Most become human edits. The system knows its limits.

The pipeline runs every weekday on a cron job. It's processed 340 PRs. I check the dashboard once a week. That's the goal — boring reliability.

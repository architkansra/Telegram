# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I've wired dozens of agents into production pipelines, and the gap between a demo that wows on screen and a system that survives a Tuesday morning is wider than most tutorials admit. This is the playbook I use to build agent workflows that keep running without me babysitting them.

## What I Mean by "Agent Workflow"

A single LLM call is a tool. An agent workflow is a directed graph of decisions: plan, act, observe, decide, repeat. The difference matters because a workflow has state, branches, failure modes, and a cost curve that compounds with every extra step.

I define a workflow as three layers:

1. **Orchestrator** — decides what to do next based on state.
2. **Tools** — deterministic functions the agent calls (search, DB query, API call, code execution).
3. **Memory** — short-term scratchpad plus long-term storage across runs.

If I can't draw those three boxes on a napkin, the design isn't ready.

## My Default Stack

- **Orchestration:** LangGraph for branching logic, n8n for glue I don't want to code.
- **Models:** A fast model for routing (cost per call matters at volume), a strong model only for synthesis steps.
- **Tools:** Plain Python functions with typed signatures. No magic. If a tool can't be described in one sentence, split it.
- **Observability:** LangSmith traces on every run. I read traces weekly; that's where the bugs live.
- **Storage:** Postgres for state, Redis for ephemeral context.

I avoid frameworks that hide the graph. When an agent loops forever at 3 AM, I want to read the code, not debug someone else's abstraction.

## A Concrete Workflow: Inbox Triage Agent

Here's one that runs daily and saves me roughly four hours per week.

**Input:** Unread emails in a labeled folder.

**Steps:**

1. Fetch up to 50 threads via IMAP.
2. Classify each thread into one of six buckets (reply-needed, invoice, newsletter, spam, FYI, urgent).
3. For "reply-needed" threads, draft a response using thread context plus my tone examples.
4. Post drafts to Slack as buttons: Approve / Edit / Discard.
5. On approve, send; on edit, open draft in composer; on discard, archive.
6. Log every classification and outcome to Postgres for weekly review.

**Numbers:**
- Average run: 2.3 minutes, ~$0.18 in model costs.
- Classification accuracy after two weeks of prompt tuning: 94%.
- Draft acceptance rate without edits: 61%.

The 61% is the honest number. The other 39% need human editing, and that's fine — the workflow is a copilot, not an autopilot.

## The Rules I Follow

**Bound the loop.** Every agent gets a max iteration count. Mine default to 8. If it hits the cap, it escalates to me with the trace attached. Unbounded loops are the #1 cause of runaway bills.

**Make tools boring.** A tool does one thing and returns structured JSON. No "smart" tools that also decide. Decision-making lives in the orchestrator.

**Separate read from write.** An agent can read freely; writes require a checkpoint I approve (or a rule-based auto-approve for low-risk actions like archiving newsletters). This single split has prevented every catastrophic mistake I've nearly made.

**Version prompts like code.** Prompts live in git. Each change is a PR with the eval diff attached. I run a 40-case eval suite before merging. It takes six minutes and has saved me from three regressions.

**Log decisions, not just outputs.** I want to know *why* the agent picked bucket 4. The trace includes the reasoning token. Without it, debugging is guessing.

## The Honest Limitation

Here's the trade-off nobody puts on the landing page: agent workflows are only as reliable as their worst tool. I've had a perfectly tuned orchestrator fail because a third-party API returned a 200 with an empty body on a Sunday. The model then hallucinated a success path because the tool "succeeded."

My mitigation is a contract layer: every tool returns `{ok, data, error}`, and the orchestrator treats anything not `ok` as a hard stop, never as success. Even with that, I still budget one morning a week for trace review. If you're not willing to spend that time, an agent workflow will drift silently until it breaks something expensive.

## When I Don't Use Agents

- Deterministic tasks with one right answer (use a script).
- High-stakes decisions with no rollback (human in the loop, always).
- Anything where latency under 200ms matters (agents are slow by nature).

## Closing

The agent workflows that earn their keep aren't the cleverest ones. They're the ones with tight tool contracts, bounded loops, human checkpoints on writes, and a standing calendar block for trace review. Build those habits first. The model choice matters far less than people think.

If you build one this week, start with inbox triage. It's forgiving, the feedback loop is fast, and the ROI is visible in days. Just remember to cap the loop.

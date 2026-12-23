# AI agent workflows

# The Anatomy of an AI Agent Workflow That Actually Ships

Every agent demo looks magical. A single prompt, a flurry of tool calls, a polished answer at the end. I've built enough of them to know that the demo is the easy 20%. The other 80% is the plumbing that decides whether the thing ever leaves a notebook.

Here is the shape of an agent workflow that I've actually shipped, the pieces I consider non-negotiable, and the one trade-off I still haven't fully resolved.

## What I mean by "agent workflow"

An agent, in my working definition, is a loop: a model receives a goal, decides on an action, executes it through a tool, reads the result, and either acts again or stops. That loop is the whole architecture. Everything else is scaffolding around it.

The mistake I made early on was treating the model as the agent. It isn't. The model is the planner inside the agent. The agent is the loop plus the state it carries between iterations.

## The five pieces I won't ship without

**1. A planner with a bounded iteration budget.** Left unbounded, a planner will happily call tools forty times and burn through a context window chasing its own tail. I cap every run at a fixed number of iterations — eight for most workflows, twelve for research-heavy ones. When the budget runs out, the agent returns whatever partial result it has, clearly labeled as incomplete. That label matters more than the result.

**2. Tools with narrow, typed contracts.** Every tool my agents call takes a typed input and returns a typed output. No free-text "search the database" tools. A tool like `lookup_customer_by_email(email: str) -> CustomerRecord` is debuggable. A tool like `query_database(sql: str)` is a liability. Narrow tools also make the planner's job easier, because the model has fewer decisions to make per step.

**3. A scratchpad, not raw history.** Stuffing the full conversation into context works for short runs and collapses for long ones. I maintain a separate scratchpad — a structured list of findings, dead ends, and open questions — that gets injected into the planner's prompt each iteration. The scratchpad is rewritten, not appended, which keeps token growth roughly linear instead of exponential.

**4. Guardrails at the tool boundary.** The planner never calls a tool directly. A thin validation layer sits between them: it checks arguments against a schema, enforces rate limits, and blocks certain operations outright (deleting records, sending external messages) unless an explicit confirmation flag is set. This is where most production incidents get prevented.

**5. An evaluator that runs after the loop.** The loop produces an answer. A separate, cheaper model call checks that answer against the original goal and a small set of acceptance criteria. If it fails, the loop re-runs once with the failure reason appended. One retry, not infinite retries. Infinite retries are how you get a $400 invoice from a single user request.

## A concrete example: ticket triage

Here is the workflow I use for support-ticket triage, end to end.

1. Input: a raw ticket body plus metadata (customer tier, product area).
2. Planner receives the ticket and the available tools: `lookup_customer`, `search_kb`, `check_status_page`, `classify_ticket`.
3. Iteration 1: planner calls `lookup_customer` and `search_kb` in parallel, since they are independent.
4. Iteration 2: reads both results into the scratchpad, calls `check_status_page` if the KB results suggest a known incident.
5. Iteration 3: calls `classify_ticket` with the accumulated context.
6. Evaluator checks that the classification matches the ticket's stated symptoms and the customer's tier.
7. Output: a structured record — category, priority, suggested response draft, confidence score.

Total wall time: 4 to 9 seconds. Token cost per ticket: roughly 3,000 to 6,000 tokens depending on KB hit length. I run this on every incoming ticket. The alternative was a human reading each ticket first, which was the bottleneck.

## The numbers that matter to me

- **Iterations per run:** 3 to 5 median, 8 cap.
- **Evaluator pass rate on first attempt:** around 92%. The 8% that fail on first pass almost always pass on the single retry.
- **Cost per completed workflow:** between $0.02 and $0.08 depending on model

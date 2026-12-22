# AI agent workflows

# How I Build AI Agent Workflows That Actually Finish the Job

The first agent I shipped did what every demo does: it answered a prompt, called a tool, and then stopped. Useful for a tweet, useless for a business. The difference between a toy agent and one I trust to run overnight is not the model. It is the scaffolding around it.

Here is the workflow I use now, with the specific numbers and tools that matter.

## Start with a single, boring, measurable task

Agents fail when the goal is vague. "Research competitors" is a death sentence. "Pull pricing for these 12 SKUs from these 4 vendor sites and write them into a CSV" is a task.

I pick tasks that meet three criteria:
- One clear output format (CSV, JSON, or a filled template)
- Under 15 tool calls to complete
- A human can verify the result in under 2 minutes

If a task needs more than 15 tool calls, I split it. Long chains compound errors. A 1% mistake rate per step becomes a 14% failure rate at step 15. Splitting into three 5-step agents drops that to roughly 5% per segment, and each segment is checkable.

## The loop I actually run

For each agent I build four stages, in this order:

1. **Planner.** A small model (I use Claude Haiku or GPT-4o-mini) takes the task and writes a numbered plan with one sentence per step. No tools yet. If the plan is wrong, nothing downstream matters, so I spend the most iteration here.
2. **Executor.** A stronger model runs the plan, calling tools. I cap it at 8 tool calls before it must pause and report progress.
3. **Critic.** A separate model instance checks the output against the original task, not against the plan. Plans drift; the task does not.
4. **Human gate.** For anything that writes to a system of record (email send, database write, payment), a human clicks approve. No exceptions.

The critic step is the one most people skip, and it is the one that catches the most failures. My critic prompt is roughly: "Here is the original task. Here is what the agent produced. List, in bullets, any requirement not met. If all are met, output only the word DONE." That word-only contract makes parsing trivial and catches hallucinated completion.

## Tooling choices that saved me time

- **Browser automation:** Playwright, not Selenium. Headless Chrome with explicit waits (`wait_for_selector`) cut my flaky-run rate from about 30% to under 5%.
- **Structured output:** I force JSON schema on every tool result. Free-text tool outputs get parsed by a second LLM call, which is slow and lossy. Schema first, always.
- **State:** I store agent state in a SQLite file per run, not in memory. When a run dies at step 9, I resume from step 9, not step 1. This alone cut my wasted token spend by roughly 60%.
- **Retries:** exponential backoff with 3 attempts, then fail loudly. Silent retry loops are how agents run for 40 minutes and produce garbage.

## A concrete example

A client needed weekly competitor price tracking across 6 sites. My workflow:

- Planner writes 6 steps (one per site) plus a merge step.
- Executor uses Playwright to scrape each site, 2-3 calls per site.
- Results land in SQLite as `{site, sku, price, timestamp}`.
- Critic checks: are all 6 sites present? Are prices numeric? Is the timestamp within the last hour?
- Human gate: I review a diff against last week's prices before the CSV gets emailed to the client.

End to end: about 90 seconds per run, roughly 4,000 tokens. Before I added the critic, I shipped one run with a price of "$0.00" for a $400 product because the page had not loaded. The critic caught it on the next iteration; before that, it reached the client.

## The honest limitation

This workflow is slow to build. A single reliable agent takes me 2-3 days of iteration before I trust it unsupervised. The critic and the human gate add latency that breaks the "magic" demo feeling. If your use case needs sub-second responses or you cannot tolerate a human in the loop, this approach will frustrate you. It is built for correctness over speed, and that trade-off is permanent.

If you are starting out, build one agent for one task, run it 20 times manually, and only then remove the human gate. Everything else is theater.

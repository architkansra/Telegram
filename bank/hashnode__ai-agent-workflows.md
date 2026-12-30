# AI agent workflows

# I Replaced a 6-Hour Weekly Reporting Task With a 14-Minute Agent Loop

The task was boring in the worst way: every Monday I pulled numbers from four sources, reformatted them, wrote a short narrative, and dropped the result into a Slack channel. Six hours. Every week. For two years.

I didn't automate it with a script first because each source had a slightly different schema, and the narrative part needed actual judgment — "Sales are up but churn spiked, here's probably why." A plain ETL pipeline couldn't write that sentence.

So I built an agent workflow instead. Here's the exact shape of it, what broke, and what I'd do differently.

## The architecture: three agents, one router

I split the work into three specialized agents plus a tiny router that decides which one runs next.

1. **Collector** — pulls raw data from the four sources: Stripe, HubSpot, our internal Postgres DB, and a Google Sheet that the CS team still insists on maintaining. Each tool call returns JSON. The Collector doesn't interpret anything; it just fetches and stores structured output.
2. **Analyst** — reads the Collector's output and produces a findings list: metric, value, delta vs. prior period, and a one-line hypothesis for any movement over 10%.
3. **Writer** — takes the findings list and drafts the Slack message in our house style, including a "watch item" section at the bottom.

The router is a simple if/then loop in Python, not an LLM. It checks whether each agent's output validates against a Pydantic schema. If validation fails, it retries that agent once with the error message appended. If it fails twice, it halts and pages me.

That retry-with-error pattern is the single most useful trick I learned. Most "agent failures" are schema mismatches, and feeding the validation error back to the model fixes roughly 80% of them on the second pass.

## The numbers that actually matter

- **Time per run:** ~14 minutes wall-clock, of which ~11 minutes is waiting on the LLM. The actual tool calls total about 40 seconds.
- **Cost per run:** $0.18 in API calls. The Analyst is the expensive one because it receives the full findings context.
- **Accuracy on the narrative:** I spot-checked 20 consecutive runs. 17 were publish-ready. 2 needed a one-line tweak. 1 misattributed a churn spike to pricing when it was actually a billing bug. I caught that one before it went out.
- **Time to build:** about 3 evenings, mostly spent on prompt iteration and schema design, not code.

## The step I almost skipped: evaluation

I initially had no eval. I'd run it, read the output, think "looks fine," and ship. After the pricing-vs-billing miss, I built a tiny eval: 12 historical weeks where I already knew the "correct" narrative. I run the Analyst against those weekly and track a rubric — did it mention the right driver, did it flag the right anomaly, did it avoid inventing numbers.

That eval has caught two regressions when I changed models. Without it I would've shipped both silently.

## The honest limitation

The Writer agent is the fragile part. It's the one that sounds like a person, which means it's the one that can hallucinate a confident-sounding causal claim. I've mitigated this by constraining its inputs — it may only reference findings the Analyst produced, and the final message gets a generated "sources" footer listing which data points each sentence used. But the model still occasionally smooths over uncertainty ("churn rose due to pricing pressure" reads cleaner than "churn rose and pricing is one possible factor"). I re-read every draft before it posts. That review takes about 90 seconds and it's the one human step I haven't been able to remove.

## What I'd tell you if you're starting

- Start with the dumbest possible router. A Python function with if/else is more debuggable than a "planner" agent, and you'll spend your first week debugging anyway.
- Define schemas before prompts. I wrote the Pydantic models first and the prompts after. The prompts became much shorter because the schema carried the structure.
- Give each agent one job. The temptation to make one agent "just handle everything" is strong and it always ends with a prompt that's 2,000 tokens of hedging.
- Budget for eval early. Even 10 hand-labeled examples will save you from a model swap that quietly breaks your workflow.

The Monday reporting task still runs. It just takes me 90 seconds of review now instead of six hours of assembly. The remaining human step isn't laziness on my part — it's the one place where the cost of a wrong sentence is higher than the cost of reading it.

# Agent pipelines

# How I Built a Reliable Multi-Agent Pipeline (And the One Trade-Off That Still Bugs Me)

Agent pipelines sound magical in demos: one agent researches, another writes, a third checks the work, and out pops a finished deliverable. In practice, the demo works once and then breaks in seventeen ways. Here is the version I actually run in production, with the numbers and scars included.

## What I Mean by "Agent Pipeline"

I am not talking about a single agent with tools. I mean a chain of specialized agents where the output of one becomes the input of the next, and where a failure in any step does not corrupt the whole run. Concretely, my content pipeline has four agents:

1. **Researcher** — gathers source material and produces a structured brief.
2. **Writer** — drafts from the brief using a fixed template.
3. **Reviewer** — checks facts against the brief, flags unsupported claims.
4. **Formatter** — converts approved drafts into final markup.

Each agent is a separate LLM call with its own system prompt, its own temperature, and its own retry budget. They do not share memory. They share only the artifact passed between them, as JSON.

## The Architecture That Stopped the Bleeding

My first version was a single prompt with four sections. It failed on roughly 40 percent of runs. The fix was not a better prompt. It was splitting the work and adding a validation gate between every step.

The gate is the whole game. Between Researcher and Writer, I validate that the brief contains at least three source URLs, a stated audience, and a word-count target. Between Writer and Reviewer, I validate that the draft is parseable markdown and that every heading from the brief appears in the draft. Between Reviewer and Formatter, I require an explicit `approved: true` flag. If any gate fails, the pipeline halts and writes the partial output to a `failed/` folder with the error attached.

Halting beats retrying. Retrying a broken brief just produces a broken draft faster.

## The Numbers I Actually Track

I log every run to a SQLite database with four fields per agent: latency, token count, cost, and pass/fail. After about 600 runs, here is what I learned:

- Researcher is the slowest agent at a median of 22 seconds. It is also the most failure-prone, failing on about 8 percent of runs, almost always because a source page returned a 403 or a paywall.
- Writer is cheap and fast: median 6 seconds, 0.3 cents per run.
- Reviewer catches something on roughly 30 percent of drafts. About half of those catches are real errors; the other half are false positives where the reviewer misunderstood its own brief.
- Formatter almost never fails. If it fails, the bug is upstream.

Total cost per successful run: about 4 cents. Total wall-clock time: about 45 seconds. That is the budget I designed around. If a run takes longer than 90 seconds, it aborts and lands in the `failed/` folder for manual inspection.

## Concurrency: Run the Researcher in Parallel

The Researcher needs three to five sources. I used to fetch them sequentially, which meant five slow pages in a row and a 60-second step. Now I fetch them concurrently with a concurrency limit of 3, using `asyncio.Semaphore(3)`. The step dropped to a median of 12 seconds. The semaphore matters: unlimited concurrency got me rate-limited by two of the three sites I hit most often.

## The Retry Policy That Actually Works

I do not retry everything. I retry only transient failures: HTTP 5xx, timeouts, and malformed JSON from the model. Each agent gets two retries with exponential backoff starting at 2 seconds. A content-quality failure — a brief with only one source, a draft missing a heading — is not retried. It is halted, because retrying the same inputs reproduces the same failure.

I also cap retries per pipeline run at 4 total. Without the cap, a bad run could loop for minutes and rack up cost. With the cap, a broken run dies in under 30 seconds.

## The One Trade-Off That Still Bugs Me

Here is my honest limitation. The Reviewer is the weakest link, and I have not fixed it. It produces false positives about 15 percent of the time, which means a human still has to look at flagged drafts before they ship. I could tune the prompt, but every tightening reduces real catches. I could add a second reviewer, but that doubles cost and latency for a marginal gain. I could switch to a larger model for review, but the cost jumps from 0.4 cents to about 3 cents per run, and at that price the pipeline stops being cheap enough to run unattended.

So I accept the 15 percent false-positive rate and keep a human in the loop for flagged items. The pipeline is still valuable — it cuts my hands-on time by roughly 70 percent — but it is not the fully automated machine the architecture diagram suggests. If you are building one of these, budget for a human reviewer at the end. The agents will get you 80 percent of the way, and the last 20 percent is where the money is.

## If You Are Starting Today

Three rules I would give myself on day one:

- Validate between every step. JSON schema validation costs milliseconds and saves hours.
- Log cost and latency per agent from the first run. You cannot optimize what you do not measure, and agent costs compound in ways that are invisible until the bill arrives.
- Separate "transient failure" from "quality failure" in your retry logic. Treating them the same is the most common reason pipelines loop forever.

That is the whole system. Four agents, four gates, a concurrency limit of 3, two retries per agent, four total retries per run, and a human at the end for the Reviewer's false positives. Not glamorous, but it ships.

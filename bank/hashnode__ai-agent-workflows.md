# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months building agent systems that failed in production before I figured out what makes them reliable. The difference wasn't better prompts or fancier models—it was treating agents like distributed systems instead of chatbots.

## The Architecture That Works

My production agents follow a three-layer pattern:

**Orchestration Layer** — A state machine (I use Temporal, but a simple Redis-backed queue works for lighter loads) that tracks what step we're on, handles retries, and enforces timeouts. Every agent run gets a correlation ID. If something fails at step 4 of 7, I can resume from step 4, not step 1.

**Execution Layer** — Stateless workers that do one thing: call an LLM, hit an API, transform data, write to a database. No business logic lives here. Each worker has a strict contract: input schema, output schema, max latency budget (mine: 30 seconds p99).

**Observability Layer** — Structured logs with the correlation ID, plus spans for every LLM call (model, tokens, latency, cost). I ship these to Honeycomb. When an agent goes sideways, I can trace the exact path and see which step burned $0.47 on a 12k-token prompt that returned garbage.

## Concrete Patterns I Use

**Tool calling with schemas, not strings.** Every tool has a JSON Schema. The agent doesn't "decide" to call a tool—it outputs a structured object that my executor validates before running. Invalid calls get rejected with the schema error fed back to the model. This cut hallucinated tool calls from ~15% to under 1%.

**Explicit checkpoints.** Long-running workflows (data pipeline agents, research agents) persist state every 2-3 steps. If the workflow crashes at step 8 of 12, I lose ~4 minutes of compute, not 40. The checkpoint includes: current step, accumulated context, any external resource IDs (file handles, API pagination cursors).

**Budget guards.** Every agent run has a hard token ceiling and a dollar ceiling. My research agent: 50k tokens max, $2.00 max. When it hits either, it stops and returns what it has. This prevented a runaway loop that would have cost $47 last month.

**Human-in-the-loop gates.** For irreversible actions (sending emails, merging PRs, charging cards), the agent produces a proposed action and pauses. A human approves via a simple Slack workflow. The agent resumes with the approval token. Zero autonomous disasters so far.

## A Real Example: My Content Repurposing Agent

Takes a blog post URL → outputs Twitter thread, LinkedIn post, newsletter blurb, and three FAQ entries.

**Steps:**
1. Fetch + clean HTML (readability-lxml, 2s)
2. Extract sections + key claims (structured prompt, 8k tokens)
3. Generate each output format in parallel (4 workers, ~15s total)
4. Score outputs against brand voice rubric (separate LLM call, 3k tokens)
5. If any score < 7/10, regenerate that format once (max 1 retry)
6. Package + write to Notion database + notify Slack

**Numbers:** 94% success rate over 200 runs. Average cost: $0.31. Median latency: 42 seconds. The 6% failures are almost all step 1 (paywalled content, Cloudflare challenges).

## The Limitation I Haven't Solved

**Context window management during long iterative loops.**

My coding agent refactors a 2,000-line file by reading 500 lines, proposing changes, applying, then moving to the next chunk. By chunk 4, the early context is gone. The agent starts making changes that conflict with chunk 1's decisions. I've tried: summarizing previous chunks (loses nuance), keeping a running "decisions log" (grows unbounded), and vector retrieval over past context (retrieves wrong things 30% of the time).

Current workaround: I cap iterative agents at 3-4 steps and force a human review. Not elegant. If you've cracked this, I'm genuinely curious what works for you.

## What I'd Tell My Past Self

Don't build a framework. Build one agent that solves one painful problem. Instrument it obsessively. Let the patterns emerge from the failures. The framework, if you need one, will extract itself from the second or third agent—not the first.

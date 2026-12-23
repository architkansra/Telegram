# AI agent workflows

# Building AI Agent Workflows That Actually Hold Up in Production

I spent three months rebuilding an agent system that worked beautifully in demos and fell apart the moment real users touched it. The fix wasn't a better model. It was changing how I thought about workflows. Here's what I learned, with the concrete patterns I now use on every project.

## Start by killing the single-prompt reflex

My first instinct, like everyone's, was one big prompt: "You are an agent. Do the task. Use these tools." It felt elegant. It was a disaster.

The failure mode is specific. A single prompt agent has to decide *what* to do, *in what order*, *with which tool*, *whether the result is good*, and *when to stop* — all in one forward pass. Each decision compounds on the others. One wrong tool call poisons the rest of the chain, and there's no checkpoint to recover.

The pattern that replaced it: split the workflow into named stages with explicit contracts between them. Something like:

1. **Plan** — produce a JSON list of steps, nothing else
2. **Execute** — run one step at a time, returning structured output
3. **Verify** — check the result against a schema before passing it forward
4. **Decide** — loop back to plan, continue, or stop

Each stage gets its own prompt, its own temperature (0 for planning and verification, 0.3 for execution), and its own token budget. The overhead is roughly 20% more tokens. The reliability improvement is not 20% — it's the difference between 60% and 95% task success in my measurements.

## Tool design matters more than model choice

I've run the same workflow on three different models. The variance in success rate between models was about 8%. The variance between *good* and *bad* tool definitions was 34%. Tools win.

Three rules I follow now:

**One tool, one job.** `search_web` that also parses and summarizes results is three tools wearing a trench coat. Split it: `search_web(query) -> list[{title, url, snippet}]`, then `fetch_page(url) -> text`, then `summarize(text, question) -> string`. The agent's accuracy at choosing tools jumped when each tool did one thing.

**Descriptions are the spec.** The `description` field is not documentation for humans. It's the primary input the model uses to decide when to call the tool. I write them as if briefing a new hire: "Use this when you need the current price of a product from a retailer's page. Do not use for general web search. Input must be a full URL including https." Vague descriptions cause the model to reach for the tool at wrong moments.

**Return errors as data, not exceptions.** When a tool fails, return `{"error": "timeout", "retryable": true}` instead of raising. The agent can then decide to retry, skip, or ask for clarification. Swallowed exceptions make the whole workflow silently fail.

## The execution loop: cap it, log it, make it boring

My execution loop looks like this in pseudocode:

```
state = initial_state
for attempt in range(MAX_ATTEMPTS):  # I use 5
    step = planner.next(state)
    if step is None: break
    result = executor.run(step)
    verified = verifier.check(result, step.expected_schema)
    if not verified.ok:
        state.errors.append(verified.reason)
        continue
    state = state.apply(result)
    logger.write(step, result, verified)
```

Three things I learned the hard way:

**Always cap attempts.** An uncapped loop with a confused model will burn tokens until your quota dies. Five attempts handles 99% of real cases. For the remaining 1%, return a partial result with an explanation rather than looping forever.

**Log every step to a structured file.** Not just errors — every plan, every tool call, every verification result. When something fails in production, the log is the only way to reconstruct what happened. I use a simple JSONL file, one line per step, flushed immediately.

**Make the planner stateless.** The planner reads the current state and produces the next step. It doesn't remember previous plans. This sounds wrong, but it means a bad plan doesn't corrupt the next one. State lives in the state object, not in the planner's conversation history.

## Memory: keep it small and typed

I tried giving agents access to full conversation history, vector databases, and scratchpads. The scratchpad approach won.

My current setup: a typed state object with three fields — `facts` (list of confirmed facts with sources), `open_questions` (list of strings), `completed_steps` (list of step IDs). That's it. No embeddings, no retrieval, no long context window stuffing.

The constraint forces the agent to be explicit about what it knows. When it needs something it doesn't have, that becomes an open question, which becomes the next planned step. Vague "I'll remember this" behavior disappears.

Token cost: this adds roughly 200 tokens per step. For a 10-step workflow, that's 2000 tokens total. Negligible.

## Evaluation: build it before you need it

I used to evaluate agents by running them manually and eyeballing results. This is how I shipped the broken version.

What I do now: a set of 30 test cases with expected outputs, run on every change to prompts, tools, or loop logic. Not 300 — 30 is enough to catch regressions, small enough to run in under two minutes. Each test case has:

- Input (the task)
- Expected final state (checked with a loose equality, not exact string match)
- Maximum allowed attempts
- A list of tools that must be called (to catch the agent

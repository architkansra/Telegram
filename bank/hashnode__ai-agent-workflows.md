# AI agent workflows

# How I Build Multi-Step AI Agent Workflows That Don't Fall Apart

I spent about four months building agent workflows before I stopped treating them like fancy chatbots. The difference is everything. A chatbot answers a question. An agent does work — reads files, calls APIs, makes decisions, hands off to the next step. And when you chain enough steps together, small failures compound fast.

Here's the architecture and the rules I actually use.

## The three-layer pattern I default to

Every workflow I build has the same shape:

1. **Planner** — a model call that takes the user goal and outputs a structured plan (JSON, not prose).
2. **Executor loop** — iterates over the plan's steps, calling tools, feeding results back.
3. **Verifier** — a separate model call that checks the final output against the original goal.

The verifier is the layer most people skip. I skipped it for the first two months and paid for it in silently wrong outputs.

## Concrete stack

I use Claude (Sonnet for planning, Haiku for tool steps) wired through the Anthropic SDK. LangGraph for the state machine. Pydantic for tool schemas. SQLite with WAL mode for state persistence between runs. That's it. I've tried AutoGen and CrewAI; I keep coming back to explicit state machines because when something breaks at step 7 of 12, I want to replay from step 6, not restart the conversation.

## State: the thing that actually matters

The single biggest lesson: the agent's memory of its own progress is a data structure, not a message list. My workflow state is a Pydantic model with fields like `goal`, `plan`, `completed_steps`, `artifacts`, `errors`, `current_step_index`. The LLM messages are derived from this state, not the other way around.

When I used to pass the full message history into each call, context bloat made step accuracy degrade around step 5-6. With structured state plus a compact "recent tool results" window of the last 3 outputs, accuracy held through 12-15 steps.

## Tool design rules I actually follow

- **One tool, one job.** `read_file` reads. `search_files` searches. Combining them into `file_ops` made the model pick wrong sub-actions 30% more often in my testing.
- **Return structured data, not prose.** `{"matches": [{"path": "...", "line": 42}]}` beats "I found 3 files matching..."
- **Fail loudly.** Tools return `{"error": "file not found", "path": "..."}`. Silent empty results caused the agent to hallucinate that the search succeeded.
- **Cap tool output.** 2000 tokens max per result. Longer outputs go to a file and the tool returns a pointer.

## The retry policy that works

Three rules:

1. Retry a failed tool call once with the same arguments. Transient errors are real.
2. Retry a *logical* failure (bad output, verifier rejection) with the error appended to the step context — never retry the same thing blindly.
3. Hard cap at 3 retries per step, then escalate to a human-in-the-loop queue. I use a simple Redis list for the queue; a Slack message with the state JSON attached.

In practice, rule 2 fires about 15% of the time in my doc-analysis workflow. Rule 3 fires maybe 2% of the time. That 2% is where my agent earns its keep — it's the stuff that genuinely needs a person.

## Cost numbers from my real workload

My document-analysis workflow processes ~40-page contracts:
- Planner: 1 call, ~2k input tokens, Sonnet
- Executor: 8-12 tool steps, Haiku, ~500 tokens each
- Verifier: 1 call, Sonnet, ~3k tokens (includes the full output)
- Total: roughly $0.08-$0.12 per document end to end.

The verifier adds about 25% to the cost. I tried removing it once to save money. Within a week I had a client email about a missed clause that the verifier would have caught. The verifier stayed.

## The honest limitation

Agents are bad at novel judgment calls and great at structured repetition. My workflow handles "extract these 15 clause types from a contract" well. It handles "should we sign this contract" — no. The boundary is: if the task has a clear success criterion I can write as code, agent it. If the success criterion is "use your judgment," it's a human task with maybe an agent as a drafting assistant.

I also have a hard rule: no agent writes to production systems directly. Every write goes through a human approval gate. Not because the agent is usually wrong — because the cost of one wrong write is asymmetric with the cost of a human click.

## Getting started if you want to try this

Build the smallest version first. One planner, two tools, one verifier, one document type. Get it to 95% accuracy on 50 real examples before you add a second workflow. I skipped this and built three workflows in parallel; all three were mediocre. I then killed two and finished the third properly. The finished one is the one that actually makes money.

That's the whole thing. The architecture is simple. The discipline is the hard part.

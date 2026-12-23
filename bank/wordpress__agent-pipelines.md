# Agent pipelines

# Building Agent Pipelines That Don't Fall Apart at Step Three

I've shipped enough agent pipelines to know the pattern: the demo works on Tuesday, production breaks on Wednesday, and by Friday you're wondering why you didn't just write a script. The gap between a working agent and a working pipeline is almost never the model. It's everything around it.

Here's how I structure agent pipelines now, after a few painful iterations.

## What an Agent Pipeline Actually Is

A single agent call is a prompt and a response. A pipeline is a sequence where each step's output becomes the next step's input, and somewhere in that chain a model has to decide what to do next. The moment you introduce branching — "if the retrieval returned nothing, try a different query" — you've left scripted territory.

The danger isn't complexity. It's invisible failure. A pipeline can produce a confident, well-formatted wrong answer, and nothing in your logs will tell you it happened.

## The Five-Step Structure I Actually Use

I stopped writing pipelines as one big prompt and started breaking them into five explicit stages. Each stage has a contract: defined input, defined output, defined failure mode.

**1. Intake and normalization.** Raw input in, clean structured data out. This is where I strip noise, validate schema, and reject garbage before it reaches an expensive model call. I use Pydantic for this. If the input doesn't validate, the pipeline stops here with a clear error, not a hallucination downstream.

**2. Retrieval.** Fetch relevant context. I use hybrid search — dense embeddings plus keyword — because pure semantic search misses exact terms like product SKUs and error codes. My chunk size is 512 tokens with 64-token overlap. I retrieve 8 chunks, then re-rank to the top 4. That re-ranking step cost me an afternoon to add and cut my wrong-answer rate roughly in half.

**3. Planning.** The model decides what to do. This is the one step where I let the model be creative, but I constrain the output format hard: a JSON array of actions with a schema I validate against. If it produces something that doesn't parse, I retry once with a stricter prompt, then fail. Two retries max. Three is where pipelines start hiding problems.

**4. Execution.** Run the planned actions — tool calls, API requests, database queries. Each action runs in isolation with its own timeout (8 seconds default, 30 for anything hitting an external API). I log every input and output. If an action fails, the pipeline doesn't crash; it records the failure and continues, because the plan can often still be partially useful.

**5. Synthesis and validation.** The model writes the final answer, but a separate validation pass checks it against the retrieved facts. I use a second, cheaper model for this — same family, smaller size. It scores the answer for groundedness: does every claim trace back to retrieved context? Below a threshold, the answer gets flagged for review rather than shipped.

## The Three Failure Modes That Keep Coming Back

**Context window pressure.** Pipelines accumulate state. By step four, you've got the original input, retrieved chunks, the plan, tool results, and conversation history. I set a hard budget: 60% of the context window for accumulated state, 20% for the current prompt, 20% reserved for the response. If state exceeds the budget, I summarize aggressively rather than truncate — truncation loses the wrong things.

**Tool call loops.** An agent that can call tools will sometimes call the same tool three times with the same arguments because the result "didn't look right." I track tool calls by hash of arguments. Three identical calls in one pipeline run triggers an abort. It's crude but it works.

**Silent degradation.** The model gets worse at following the plan format as the context grows. I monitor parse success rate per step. If it drops below 95% over a rolling window of 50 runs, I get an alert. This catches prompt drift before users notice.

## Tooling Choices

- **Orchestration:** LangGraph. I tried building my own state machine twice. The first version broke on branching. The second version broke on retries. LangGraph handles both, and the graph visualization is genuinely useful for debugging.
- **Observability:** LangSmith or OpenTelemetry with a custom exporter. Every span includes the model, token counts, latency, and the full prompt/output. Without this, debugging a pipeline failure is archaeology.
- **Validation:** Pydantic for schemas, JSON Schema for model output constraints. I use constrained decoding where the provider supports it — it eliminates parse failures almost entirely.
- **Testing:** I keep a golden dataset of 40 inputs with expected outputs. Every change to the pipeline runs against it. Not a benchmark — a regression suite. It catches the changes that "obviously" can't break anything.

## The Honest Trade-off

Here's the thing I don't love admitting: pipelines like this are slower and more expensive than a well-crafted single prompt with good retrieval. For a lot of use cases, the single prompt wins. I've built pipelines that were objectively worse than a simpler approach, and the only honest fix was deleting half the steps.

The pipeline earns its complexity only when the task genuinely requires branching decisions that a single prompt can't make reliably. Routing customer tickets by intent and urgency? Single prompt. Researching a topic across multiple sources, deciding what to read next based on what you've found so far? Pipeline.

The other cost: every step is a failure point, and every failure point needs monitoring. A five-step pipeline with logging, validation, and retries at each step is roughly 3x the engineering effort of a single agent call. I budget for that upfront now instead of discovering it in week three.

## Where I'd Start

If you're building your first pipeline, don't start with the full five-step structure. Start with intake and execution only — validate input, call one tool, format output. Add retrieval when you have a real need for external knowledge. Add planning when you have evidence that the model makes better decisions when it writes them down explicitly. Add synthesis validation last, because it's the most expensive step to get right and the least impactful until the other four are solid.

The best pipeline I've built is the one where I could explain every step's purpose in one sentence. If I can't do that for a step, it doesn't belong in the pipeline yet.

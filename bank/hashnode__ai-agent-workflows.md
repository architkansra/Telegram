# AI agent workflows

# Building Deterministic AI Agent Workflows

I spent three months debugging an agent that kept rewriting its own instructions mid-task. The fix wasn't a smarter model. It was a harder boundary between planning and execution.

Most people describe AI agents as autonomous systems that reason and act. In practice, an agent workflow is just a loop: the model proposes an action, a tool executes it, the result feeds back into the model, and the cycle repeats until a condition is met. Without strict boundaries, that loop becomes expensive and unpredictable.

Here is the workflow I run in production.

## The four-node pattern

I split every agent into four roles:

1. **Planner**: Receives the goal and emits a ordered list of sub-tasks in JSON.
2. **Executor**: Picks one sub-task, selects a tool, and calls it.
3. **Evaluator**: Compares the tool output against the sub-task requirements and returns pass/fail with a reason.
4. **Memory**: Stores the full trace in a key-value store so the planner can resume after a failure.

Each role is a separate model call with its own system prompt and temperature setting. I never let the executor also evaluate its own work.

## A concrete example: source-to-summary

The goal is to read three source documents and produce a verified summary.

**Step 1 — Plan.** The planner receives the URLs and returns:
```json
{
  "sub_tasks": [
    {"id": 1, "action": "fetch", "target": "url_1"},
    {"id": 2, "action": "fetch", "target": "url_2"},
    {"id": 3, "action": "fetch", "target": "url_3"},
    {"id": 4, "action": "synthesize", "target": "all_facts"},
    {"id": 5, "action": "verify", "target": "draft_summary"}
  ]
}
```

**Step 2 — Execute.** The executor calls a fetch tool for sub-task 1. I cap each tool call at 30 seconds and allow three retries with exponential backoff before marking the node failed.

**Step 3 — Evaluate.** The evaluator checks whether the fetched text contains the expected title and at least 200 words of body content. If it fails, the planner revises the remaining sub-tasks instead of the executor blindly retrying the same broken URL.

**Step 4 — Synthesize.** Once all fetches pass, a separate model call merges the facts into a draft. I set temperature to 0.2 here and limit output to 1,200 tokens.

**Step 5 — Verify.** A final model call compares the draft against the raw facts line by line. It returns a confidence score. If the score is below 0.8, the draft goes back to synthesis with the specific violations attached.

## Settings I use

- Planner temperature: 0.1
- Executor temperature: 0
- Synthesizer temperature: 0.3
- Verifier temperature: 0
- Max loop iterations: 6 per goal
- Context window per step: 4,000 tokens
- State store: Redis, with a 24-hour TTL on active traces

I serialize every tool input and output as JSON and validate against a schema before passing it to the next node. This prevents the model from injecting conversational filler into a tool call.

## The honest trade-off

This structure is deterministic enough to debug, but it is not flexible. Adding a new tool requires updating the planner prompt, the executor schema, and the evaluator logic. I accept slower development speed in exchange for being able to reproduce any failure by replaying the stored trace. If your use case requires open-ended exploration rather

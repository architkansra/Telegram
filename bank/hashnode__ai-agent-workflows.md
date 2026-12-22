# AI agent workflows

# How I Structure AI Agent Workflows So They Don't Go Off the Rails

The first agent I shipped ran for eleven minutes, burned through a $40 API bill, and produced a one-paragraph summary that was wrong. It kept calling the same search tool with slightly different queries, never deciding it had enough information. That run taught me the lesson that shapes every workflow I build now: an agent is not a chatbot with tools bolted on. It is a state machine where some transitions happen to be LLM calls.

Here is the structure I use for any agent that has to run unattended.

## The four layers I always separate

I split every workflow into four distinct layers and I refuse to let them bleed together.

1. **Planner.** Takes the goal and the current state, returns the next action as structured JSON. Never executes anything.
2. **Executor.** Takes one action, calls the tool, returns raw output. Never interprets it.
3. **Verifier.** Looks at the raw output and the original goal, decides whether we are done or need another step.
4. **Guardrails.** Hard limits that cannot be overridden by any model output.

The reason for the separation is debugging. When a run goes wrong, I want to read a log that says "Planner chose X, Executor returned Y, Verifier said Z." If the planner and executor share a prompt, I can never tell which one hallucinated.

## State moves as JSON, not prose

Between steps I pass a typed object, not a paragraph. A typical state for a research agent looks like this:

```json
{
  "goal": "Summarize the pricing model of Competitor X",
  "facts": [
    {"claim": "Charges per seat", "source_url": "...", "confidence": "high"}
  ],
  "tried_queries": ["competitor x pricing", "competitor x plans"],
  "tool_calls_used": 3,
  "token_budget_remaining": 4200
}
```

The planner receives this object and must emit an action matching a Pydantic schema. If it emits free text, the run fails loudly instead of drifting. I use Pydantic with `model_validate` on every model output. That single habit eliminated most of my "agent went rogue" incidents.

## The guardrails I actually enforce

These are hard-coded checks the model cannot talk its way past.

- **Tool call cap:** 6 calls per run. After that, the verifier is forced to produce a best-effort answer from what it has.
- **Token budget:** 8,000 tokens total, tracked across planner, executor summaries, and verification. The run aborts with a partial result if exceeded.
- **Timeout:** 90 seconds wall-clock per run.
- **Loop detection:** if the same tool is called with arguments that hash to an identical value twice, the run stops. This catches the exact failure mode from my first agent.
- **Cost ceiling:** $0.25 per run. I log spend per step and kill the run if projected cost crosses it.

## The verifier is a separate model call with a different prompt

My biggest early mistake was letting the planner decide when it was done. The planner always thinks it is done too early. Now the verifier runs a completely different prompt that only asks one question: "Given the goal and these facts, what is still missing?" If the answer is "nothing," the run ends. If it names a gap, that gap becomes the planner's next objective.

This adds one extra LLM call per step, roughly 300 tokens. It is the single highest-ROI change I made. Before adding it, about one in four runs shipped incomplete answers. After, fewer than one in twenty.

## A concrete example: a competitor-pricing agent

Goal: produce a pricing summary for a named competitor.

1. Planner reads state, emits `search_web` with query "competitor X pricing plans".
2. Executor calls the search API, returns top 5 results as raw snippets.
3. Verifier checks coverage. Usually it wants the actual pricing page, so it asks for `fetch_page` on the pricing URL.
4. Executor fetches and returns cleaned text.
5. Verifier confirms price points are present. Run ends.
6. A final formatter (not an agent, just a prompt) turns facts into the output shape the caller expects.

Typical run: 4 tool calls, ~6,500 tokens, 18 seconds, about $0.11 with a mid-tier model.

## Model choice and cost

I run the planner and verifier on a capable model (GPT-4o class) because bad planning ruins everything downstream. I run the executor's summarization step on a cheaper model (GPT-4o-mini class) because it is just compressing retrieved text. That split

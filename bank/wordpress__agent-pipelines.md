# Agent pipelines

# How I Build Agent Pipelines That Don't Fall Apart After Three Steps

I've shipped enough multi-step agent systems to stop trusting the happy path. The first version of any pipeline always looks elegant in a notebook: prompt in, tools called, answer out. Then it hits real inputs and unravels. Here's the architecture I actually run in production, and the one trade-off I accepted to make it stable.

## The Six-Stage Shape

Every pipeline I build follows the same six stages, in this order:

1. **Intake** — normalize the request into a typed schema before any model sees it
2. **Plan** — a single LLM call produces a structured plan (JSON, not prose)
3. **Dispatch** — deterministic code walks the plan and calls tools
4. **Validate** — each tool result is checked against a schema before it re-enters context
5. **Synthesize** — final answer assembled from validated results only
6. **Audit** — log the plan, every tool call, token counts, and the final output

The reason this survives contact with reality is that stages 2 and 4 are separated by code I control. The model proposes; my code disposes. That single boundary eliminated roughly 70% of the silent failures I used to see.

## Intake: Kill Ambiguity Early

I never let raw user text reach the planner. Intake parses it into a small Pydantic model with maybe five fields: `goal`, `constraints`, `entities`, `output_format`, `max_steps`. If parsing fails, the pipeline returns a clarification prompt instead of guessing. This costs one extra round-trip but prevents the planner from hallucinating intent.

## Planning: Force Structured Output

The planner gets the typed intake and returns a list of steps like this:

```json
[
  {"step": 1, "action": "search_docs", "args": {"query": "..."}, "depends_on": []},
  {"step": 2, "action": "summarize", "args": {"target": "$step1.result"}, "depends_on": [1]}
]
```

I use a schema-validated response (function calling or JSON mode) and reject anything that doesn't conform. Prose plans are useless because downstream code can't reliably parse them. I cap plans at eight steps; beyond that, the failure rate climbs steeply.

## Dispatch: Deterministic, Not Agentic

Here's where I diverge from the "let the model decide everything" crowd. Dispatch is plain Python. It reads the plan, resolves dependencies between steps, runs independent steps in parallel where safe, and passes results forward. No model in the loop. Tools are registered in a dict mapping action names to callables, and every callable has a timeout (I default to 15 seconds).

Parallelism matters more than people think. A plan with three independent lookups that run sequentially costs 3x the latency for no benefit.

## Validation: The Stage Most People Skip

Every tool result gets validated before it's added to the context that feeds synthesis. I check three things:

- Did it return without an exception?
- Does it match the expected schema?
- Is it non-empty (or explicitly allowed to be empty)?

Failures here don't kill the pipeline. They produce a structured error object that the synthesizer receives with a flag like `{"status": "failed", "reason": "timeout"}`. The synthesizer can then either skip that branch or report partial results. This is far better than letting a malformed blob poison the final answer.

## Synthesis and Audit

Synthesis only sees validated results. I pass them as a JSON block in the system prompt with clear instructions to cite which step each claim came from. Audit logs everything to a structured store (I use a simple Postgres table) including token counts per stage, which makes cost regressions trivial to spot.

## The Trade-off I Accepted

I gave up adaptive replanning. When a step fails, my pipeline does not ask the model to rewrite the plan on the fly. It either uses fallback logic I've written or returns partial results with an explanation. This means the system is less clever than a fully agentic loop, and it occasionally gives up on problems a human could have salvaged. But the failure modes are bounded and debuggable, which matters more to me than the marginal wins. Fully autonomous replanning is where pipelines become undebuggable, and undebuggable systems don't survive contact with users.

## What I'd Tell Anyone Starting Out

Start with five stages, not six. Drop audit until you have something worth measuring. Add parallelism before you add cleverness. And never, ever let the model parse its own tool output — that's the single highest-leverage mistake I see repeated.

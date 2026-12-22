# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent three months rebuilding an agent that worked perfectly in demos and failed in production. The fix wasn't a better model. It was structure.

The demo agent took a user request, called a search tool, and wrote an answer. In testing it looked magical. In production it hallucinated citations, looped on the same tool call, and occasionally returned an empty string with no error. The root cause was simple: there was no separation between deciding what to do, doing it, and checking the result. Everything lived in one giant prompt.

Here is the three-layer pattern I use now.

## Layer 1: Planner

The planner's only job is to turn a messy request into a structured plan. I give it a Pydantic schema and ask it to emit JSON, nothing else.

```python
class PlanStep(BaseModel):
    id: str
    action: Literal["search", "fetch", "extract", "summarize"]
    args: dict
    depends_on: list[str] = []

class Plan(BaseModel):
    steps: list[PlanStep]
    success_criteria: str
```

The planner never touches tools. It produces a DAG of steps plus a single sentence describing what "done" looks like. That sentence becomes the verifier's contract later. Keeping planning separate means I can log every plan, diff them across runs, and catch drift before it reaches a tool.

## Layer 2: Executor

The executor walks the DAG and calls tools. Each tool call is wrapped with tenacity retries: three attempts with exponential backoff at 1, 2, and 4 seconds. Tool outputs are validated against a Pydantic model before they are allowed into the next step. If validation fails twice, the step is marked failed and the plan aborts rather than poisoning downstream steps with garbage.

I also cap the run: maximum 8 steps, 8,000 tokens of context, and a hard 20-second timeout. These caps are not optimizations. They are circuit breakers. Without them, a confused agent will happily burn through a budget.

## Layer 3: Verifier

This is the layer I was missing. After the executor produces a candidate answer, the verifier checks it against the planner's `success_criteria` and a set of mechanical rules. For a research agent, the rule is simple: every claim that references a source must include a URL, and that URL must appear in the set of fetched pages. I check this with a regex plus a set lookup, not another LLM call. LLM-as-judge is tempting but slow and inconsistent; reserve it for subjective criteria only.

If verification fails, I do not retry the whole run. I feed the specific failure back to the planner as a single corrective step, run the executor once more, and verify again. One correction attempt, then stop. Infinite retry loops are how agents rack up bills.

## A concrete run

Take a request like "summarize the top approaches to reducing cold start latency in serverless functions."

1. Planner emits 5 steps: search, fetch top 5 URLs, extract, summarize, cite.
2. Executor runs them. Average cost per run in my setup: about $0.40 in API spend. Median latency: 9 seconds. p95: 12 seconds.
3. Verifier checks that each of the 4 claims in the summary maps to one of the 5 fetched URLs.

Before adding the verifier, my eval set of 200 prompts showed an 18% hallucination rate

# Agent pipelines

# Building Agent Pipelines That Don't Collapse Under Their Own Weight

I've watched a lot of agent pipelines fail in the same boring way: they work on the demo prompt, then slowly rot once real inputs arrive. The model isn't the problem. The plumbing is. After rebuilding the same kind of system three times, I settled on a shape that holds up, and I'm writing it down so I stop relearning it.

## What I Mean by "Agent Pipeline"

A single LLM call with a tool is not a pipeline. A pipeline is a chain of distinct stages, each with one job, where the output of one stage becomes the structured input of the next. Something like:

1. **Intake** — parse and validate the raw request
2. **Planner** — decide which tools to call and in what order
3. **Executor** — actually call the tools
4. **Synthesizer** — turn tool results into the final answer
5. **Validator** — check the answer against a schema before anyone sees it

Five stages, five prompts, five failure modes. The trick is that each stage fails *loudly* instead of *quietly*.

## Rule 1: One Job Per Stage, Enforced by Schema

The biggest mistake I made early on was letting the planner also write the final answer "to save a call." Don't. Give every stage a strict output schema and reject anything that doesn't match.

For the planner, I use a schema like this:

```json
{
  "type": "object",
  "properties": {
    "steps": {
      "type": "array",
      "maxItems": 6,
      "items": {
        "type": "object",
        "properties": {
          "tool": { "type": "string", "enum": ["search", "fetch", "calculate", "lookup"] },
          "args": { "type": "object" },
          "depends_on": { "type": "array", "items": { "type": "integer" } }
        },
        "required": ["tool", "args"]
      }
    }
  },
  "required": ["steps"]
}
```

If the model emits prose instead of JSON, the stage fails and I retry with the error appended to the prompt. That single change cut my "silent garbage output" rate to near zero.

## Rule 2: Cap the Fan-Out

Unbounded tool loops are where money and time disappear. I hard-cap every pipeline at:

- **8 tool calls total** across all stages
- **3 retries** per stage before failing the whole run
- **30 seconds** wall-clock per stage
- **$0.15** budget per request

When a cap trips, the pipeline returns a structured error, not a half-finished answer. Half-finished answers are worse than no answer — they look correct until someone acts on them.

## Rule 3: The Validator Is Not Optional

I used to treat validation as a nice-to-have. It isn't. The synthesizer will confidently produce a well-formed, wrong answer, and a regex on the output won't catch it. My validator stage gets the original request, the tool results, and the proposed answer, and answers one question: *does this answer follow from these results?*

I score it 0–1. Below 0.7, the run goes back to the synthesizer with the validator's critique appended. That loop is allowed to happen at most twice. After that, I fail the request and log everything for review.

## Rule 4: Log the Boring Stuff

Every stage logs: input tokens, output tokens, latency, tool name, arguments, and result size. Not for debugging later — for understanding cost. The first time I instrumented a pipeline properly, I found that 40% of my token spend was the synthesizer re-reading the same 4,000-token tool result three times because nothing was cached. Fixing that alone dropped my per-request cost by roughly a third.

## The Honest Trade-Off

More stages mean more reliability and more latency. A five-stage pipeline with validation runs roughly 4–6 seconds end to end for a typical request. I can get that to 1.5 seconds by collapsing intake into the planner and dropping the validator, and the demo looks great. Then a weird input arrives on a Tuesday and the whole thing confidently answers the wrong question.

I chose reliability. The latency is acceptable for the workloads I target, and the cost of a wrong answer downstream is much higher than the cost of a slower right one. If your use case is chat-style and latency-sensitive, you'll need a different shape — fewer stages, stricter prompts, and a human in the loop for anything consequential.

## One Thing I Got Wrong for Too Long

I assumed the model's confidence correlated with correctness. It doesn't, not in pipelines. The model is most confident when it's fabricating, because fabrication is easy and verification is hard. That's why the validator stage exists as a separate call with a separate prompt — it's the only thing in the system that's *asked* to be skeptical.

Build the skepticism in. Don't bolt it on after the first incident.

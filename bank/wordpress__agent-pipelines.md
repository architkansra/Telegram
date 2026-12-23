# Agent pipelines

# How I Build Agent Pipelines That Don't Break at Step Three

I lost two weeks of revenue to a pipeline that worked perfectly in testing and fell apart the moment it touched real traffic. The culprit wasn't the model — it was the handoff between step two and step three, where a loosely typed JSON blob silently dropped a field and every downstream agent hallucinated around the gap. Since then I treat pipelines like assembly lines, not conversations.

## What an agent pipeline actually is

An agent pipeline is a chain of specialized models (or tools) where the output of one becomes the input of the next. A single "do everything" agent looks impressive in a demo. In production it drifts, burns tokens, and makes decisions no one can audit. I split work into narrow agents with one job each: a classifier, an extractor, a drafter, a checker. Four agents beat one agent almost every time, provided the contracts between them are strict.

## The contract layer comes first

Before I write any prompt, I define the data shape each agent passes along. I use Pydantic models in Python and JSON Schema in n8n. Every agent receives one object and returns one object. No free-form text crosses a boundary unless a human reads it.

A typical run looks like this:

- Agent 1 (classifier): returns `{intent, confidence, language}` — about 120 tokens
- Agent 2 (extractor): returns `{entities: [...], amounts: [...], dates: [...]}` — about 400 tokens
- Agent 3 (drafter): returns `{draft, tone, length}` — about 1,800 tokens
- Agent 4 (checker): returns `{pass: bool, issues: [...], revised_draft}` — about 900 tokens

Total cost per run lands around $0.18 with GPT-4o-class models, roughly 3,200 tokens. That's cheap enough to retry.

## Guardrails that actually help

1. **Validate at every boundary.** If Agent 2's output doesn't match the schema, the run stops and logs the raw response. I never let a malformed object reach Agent 3. This single rule cut my silent-failure rate from "constant" to "rare."
2. **Confidence thresholds.** If Agent 1 returns confidence below 0.75, the pipeline routes to a human queue instead of continuing. About 6% of runs hit this path. Those are the cases that would have cost me money.
3. **Idempotent retries.** Every agent call is wrapped so a transient 503 or rate limit retries three times with exponential backoff (2s, 4s, 8s). After that, the run is marked failed and I get a Slack ping.
4. **A checker agent at the end.** The last agent never publishes. It reviews, and only on `pass: true` does output leave the pipeline. This catches roughly one in eight drafts.

## Logging I actually use

I log every run to a single table: run_id, agent_name, input_hash, output_hash, token_count, cost, latency_ms, status. That's it. No giant payloads in the hot path — those go to object storage keyed by run_id. When something breaks, I replay the run from the last good step instead of restarting from zero. Replay saves me about 70% of the cost of a fresh run on the common failure cases.

## The honest limitation

Pipelines compound errors. A 95% accurate agent chained four deep gives you roughly an 81% reliable end-to-end run, and that math bites hard once you're past three steps. I've added a fifth "verifier" agent before and watched reliability drop while cost climbed. The fix isn't more agents — it's narrower agents with better schemas and a human checkpoint at the one decision that actually costs money. In my case that's the final approve-or-reject on anything that touches a payout.

## When I'd skip a pipeline entirely

If the task fits in one prompt under 2,000 tokens and the output needs no validation, I just call the model directly. Pipelines earn their complexity when there's money, compliance, or a customer-facing artifact on the line. Everything else is overengineering dressed up as architecture.

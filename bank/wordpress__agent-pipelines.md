# Agent pipelines

# How I Build Agent Pipelines That Don't Collapse at Step Four

Most agent pipelines I see in the wild are demos wearing a trench coat. They work once, on the happy path, with a hand-picked input, and then someone asks them to run overnight and everything falls apart. I've built roughly a dozen of these for client work and my own automations, and the ones that survived have one thing in common: they were designed backward from failure, not forward from the demo.

This is the playbook I use now.

## What I Mean by "Pipeline"

A single agent calling tools in a loop is not a pipeline. It's a script with ambitions. A pipeline, to me, is a sequence of specialized stages where the output of one becomes the structured input of the next, and where each stage has a clearly defined contract: what it accepts, what it produces, and what "good enough" looks like before it hands off.

The simplest version I run in production has four stages:

1. **Intake** — parse and normalize the raw input
2. **Plan** — decide what work needs doing and in what order
3. **Execute** — do the work, with tool access
4. **Verify** — check the output against the contract before anyone sees it

The verification stage is the one most people skip. It's also the one that saves you.

## The Contract Is the Whole Game

Before I write any prompts, I write the JSON schema for every handoff. Literally a schema file. If Stage 2 hands off to Stage 3, I define exactly which fields exist, which are required, and what types they are. No prose descriptions like "a summary of findings." A `summary` string with max length 500. A `confidence` float between 0 and 1. An `errors` array that is empty on success.

This sounds pedantic. It is. It's also the reason my pipelines don't silently corrupt downstream stages. When Stage 3 receives garbage, it fails loudly at the boundary instead of producing beautiful nonsense three steps later.

I use Pydantic for this in Python. Zod works fine if you're in TypeScript. The tool matters less than the discipline of defining the contract before the prompt.

## Prompt Design: Narrow the Job, Don't Broaden It

The biggest mistake I made early on was giving each agent a rich backstory and a long list of capabilities. "You are a helpful research assistant who can search the web, summarize, analyze, and write." Those agents wander. They reinterpret their job every run.

Now each stage prompt has three parts and only three parts:

- **Role**: one sentence. "You are a classifier that assigns one category from the provided list."
- **Input**: the exact JSON it will receive
- **Output**: the exact JSON it must return, with an example

No personality. No "be thorough." Thoroughness is enforced by the schema and the verifier, not by adjectives in the prompt.

## Retry Logic: Exponential Backoff With a Cap

LLM calls fail. Rate limits, timeouts, malformed JSON. I wrap every call in a retry with exponential backoff: 2s, 4s, 8s, 16s, then give up. Maximum five attempts. After that, the stage writes a structured error and the pipeline halts gracefully rather than continuing with partial data.

The key detail: I only retry on transient errors. A 429 or a timeout gets retried. A schema validation failure does not — it gets logged and the run stops, because retrying the same broken output just wastes tokens.

## Verification: A Separate, Dumber Model

Stage 4 doesn't use my best model. It uses a cheaper, smaller one with one job: check whether the output satisfies the contract and a short list of business rules. "Does this summary mention at least one concrete number?" "Is the category one of the allowed values?" "Is the confidence above 0.6?"

I keep the verifier dumb on purpose. A smart model will rationalize bad output. A dumb model checking simple rules catches more real errors. I've measured this — swapping my verifier from a frontier model to a small one actually increased catch rate by about 15%, because the small model didn't talk itself into accepting borderline cases.

## State Management: Write to Disk Between Stages

Every stage writes its output to a file with a run ID. `runs/2024-.../stage_2_output.json`. Stage 3 reads from that file, not from memory. This means I can rerun from any stage without paying for the earlier stages again, and I can inspect exactly what happened at each boundary after a failure.

The cost of this is disk I/O and a bit of boilerplate. The benefit is debuggability, which is worth roughly 10x the cost in my experience. I've never regretted writing intermediate state. I've regretted not writing it many times.

## Parallelism Where It's Safe

Once the pipeline is reliable, I parallelize. The obvious candidate is a fan-out stage where multiple independent items get processed. I use `asyncio.gather` with a semaphore limiting concurrency to 5. Higher than that and I start hitting rate limits; lower than that and I'm leaving throughput on the table.

I do not parallelize stages that depend on each other's output. That sounds obvious but I've seen people try to overlap Stage 2 and 3 with speculative execution. Don't. The dependency is real.

## Observability: One Log Line Per Stage

Each stage emits exactly one structured log line on completion:

```
{"run_id": "...", "stage": "execute", "status": "ok", "duration_ms": 4210, "tokens_in": 1840, "tokens_out": 612}
```

That's it. No prose. When something breaks, I grep for the run ID and read five lines top to bottom. Debugging a pipeline with this format takes minutes. Debugging one with conversational logs takes hours.

## The Honest Limitation

Here's the trade-off I haven't fully solved: pipelines are brittle to upstream schema drift. When an API I depend on changes a field name, or when my own Stage 1 starts producing slightly different output after a model update, the failure surfaces at Stage 2 or 3, and the error message rarely points at the root cause. I've mitigated this with schema validation at every boundary, but I still spend real time tracing these. If you're building one of these, budget that time. It doesn't go away.

## Where to Start

If you're building your first one, build the four-stage skeleton with real schema validation and no parallelism. Run it fifty times on varied inputs. Fix what breaks. Only then

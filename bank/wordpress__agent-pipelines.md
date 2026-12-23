# Agent pipelines

# Building Agent Pipelines That Actually Ship: A Practitioner's Notes

The first time I strung three LLM calls together and called it a "pipeline," it worked on my laptop and nowhere else. The second time, I over-engineered it into a graph of eleven agents that took four minutes per run and cost more than the value it produced. The version I finally put into production for a client's document-processing workflow has four agents, runs in about 18 seconds, and costs roughly $0.04 per document. That gap between the two failures and the working system is what this post is about.

## What an agent pipeline actually is

An agent pipeline is a system where multiple LLM-driven agents are connected so the output of one becomes the input of the next, or where a coordinator dispatches work to specialists and assembles results. The key word is *connected*. A single agent with a long prompt is not a pipeline. A chain of prompts where each step is validated before passing forward is.

The simplest useful shape looks like this:

1. **Extractor** — pulls structured fields from messy input
2. **Validator** — checks those fields against rules, flags gaps
3. **Enricher** — fills gaps using a different source or tool
4. **Formatter** — produces the final artifact

Each agent has one job, a narrow prompt, and a defined input/output schema. That constraint is what makes the system debuggable.

## When to use a pipeline instead of one big prompt

I default to a single agent unless one of these is true:

- The task has distinct phases with different context needs (a legal document needs extraction, then risk scoring, then plain-language summary — three different frames of mind).
- One step needs tools the others don't (only the enricher calls a database).
- You need to retry or branch mid-flow without rerunning everything.
- A single prompt consistently drops or confuses steps beyond 600-800 tokens of instruction.

If none of those apply, a well-structured single prompt with XML-style sections will usually beat a pipeline on latency and cost.

## Four patterns I actually use

**Sequential.** Agent A → Agent B → Agent C. Good for document transformation. Each step's output is validated before handoff. This is 80% of what I build.

**Router.** A classifier agent reads input and routes to one of several specialist agents. I use this when input types vary (invoice vs. contract vs. receipt) and a single prompt would need "if invoice, do X" branching that degrades quality.

**Parallel fan-out.** One input, multiple agents working simultaneously, results merged by a final agent. I use this for analysis tasks where independent dimensions matter (sentiment, entities, risk flags). It cuts wall-clock time roughly in half versus sequential, at higher token cost.

**Hierarchical.** A manager agent plans, delegates to workers, reviews, and iterates. Powerful but expensive and slow. I've shipped exactly one of these, for a research-synthesis use case where quality justified 30-40 second runs.

## A concrete walkthrough: invoice processing

Input: a PDF invoice, possibly scanned, possibly with line items.

- **Extractor** (GPT-4o, vision enabled): returns JSON with vendor, date, total, line items, tax. Prompt is 400 tokens. Output validated against a Pydantic schema; if validation fails, retry once with the error message appended.
- **Validator** (Claude Haiku, cheaper): checks arithmetic (line items sum to total), date format, currency consistency. Returns `{valid: bool, issues: [...]}`.
- **Enricher** (GPT-4o-mini): if vendor is new, calls a vendor-lookup tool to fetch payment terms and tax status. Only runs when needed — branch in the graph.
- **Formatter** (deterministic, no LLM): renders to the client's accounting schema and writes to their system.

Total: 3 LLM calls in the happy path, 4 if enrichment runs. Schema validation between each step is what makes this production-grade. Without it, a malformed date from step 1 poisons everything downstream and you won't know until a human complains.

## Tools and frameworks

I've shipped with four setups:

- **LangGraph** — my default for anything with branching, loops, or state. Steep learning curve, excellent observability with LangSmith. State is explicit, which I want.
- **CrewAI** — fastest to prototype multi-agent flows. Role-based mental model is intuitive. I've found it harder to debug in production than LangGraph.
- **n8n with AI nodes** — right choice when the client already runs n8n and the pipeline is 70% business logic, 30% LLM. Non-engineers can read and edit it.
- **Hand-rolled with direct SDK calls** — when latency matters and I want zero framework overhead. A sequential pipeline in plain Python with async calls is maybe 100 lines. I reach for this more often than frameworks.

I've used AutoGen on two projects and found the conversation-loop model hard to bound predictably. Your mileage may vary; I just couldn't get termination conditions reliable.

## Implementation rules I follow

1. **Schema between every step.** Pydantic, Zod, or JSON Schema. Never pass free text downstream when you can avoid it.
2. **Retry with the error, not a blind rerun.** Append the validation error to the prompt. This resolves about 70% of extraction failures in one retry.
3. **Cap retries at 2.** Three failed attempts means the input is bad or the prompt is wrong; escalate to a human queue.
4. **Log every step's input, output, latency, and cost.** LangSmith, Braintrust, or a simple SQLite table. You will need this the first time a client asks "why did this document get processed wrong."
5. **Make each agent independently testable.** A folder of 20 test inputs with expected outputs per agent. Run them in CI. Prompt regressions are real and they're silent.
6. **Use the cheapest model that passes your evals.** I start with a strong model, build evals, then downgrade step by step until quality drops. Haiku often handles validation and formatting; Son

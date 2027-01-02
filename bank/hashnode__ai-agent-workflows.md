# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Guide

When I first tried to chain multiple LLM calls into a single automated process, the result was a fragile script that broke whenever a model returned an unexpected format. Over the past few years I’ve refined a repeatable pattern that works across a handful of projects—customer‑support triage, code‑review assistants, and data‑enrichment pipelines. The pattern is not a silver bullet, but it gives a solid foundation you can adapt to most agent‑style tasks.

## 1. Define a Clear Contract for Each Agent

Treat every agent like a micro‑service: it receives a well‑structured input, performs a single responsibility, and returns a predictable output.

| Agent | Input Schema | Output Schema | Typical Latency |
|-------|--------------|---------------|-----------------|
| Planner | `{goal: string, context: object}` | `{steps: Step[]}` | 120 ms |
| Executor | `{step: Step, tools: ToolSet}` | `{result: any, logs: LogEntry[]}` | 350 ms |
| Validator | `{expected: Schema, actual: any}` | `{pass: boolean, issues: Issue[]}` | 80 ms |

*Use JSON Schema (or Pydantic models) for the contracts. This makes downstream agents deterministic and lets you unit‑test each piece in isolation.*

## 2. Choose an Orchestration Layer You Can Inspect

I’ve settled on **LangGraph** for most production workloads because:

* It represents the workflow as a directed acyclic graph, so you can visualize the exact execution path.
* State is stored in a simple key‑value store (Redis works well), making retries and human‑in‑the‑loop checkpoints trivial.
* The graph definition lives in code, not in a separate DSL, which keeps version control clean.

A minimal graph looks like this:

```python
from langgraph import Graph, Node

planner = Node("planner", planner_fn)
executor = Node("executor", executor_fn)
validator = Node("validator", validator_fn)

graph = Graph()
graph.add_edge(planner, executor)
graph.add_edge(executor, validator)
graph.add_edge(validator, planner)   # loop until validator passes
```

Running `graph.run(initial_state)` gives you a full trace you can replay later.

## 3. Guardrails That Prevent Cascading Failures

Even with strict contracts, LLMs hallucinate. I add three inexpensive guardrails that have cut error‑rate from ~12 % to under 2 % in my pipelines:

1. **Schema validation** – every agent output is validated against its JSON Schema before the next node runs.
2. **Token‑budget enforcement** – each call caps at 1,500 tokens; if the model exceeds it, the orchestrator truncates and retries once.
3. **Confidence threshold** – the planner returns a `confidence` field (0‑1). If it falls below 0.7, the workflow pauses for a human review step.

These checks add ~50 ms per step but save hours of manual debugging.

## 4. Observability Without Overhead

I log three things for every node execution:

* `node_name`
* `input_hash` (SHA‑256 of the serialized input)
* `output_hash` + `latency_ms`

Storing these in a time‑series DB (InfluxDB or TimescaleDB) lets me build dashboards that answer questions like “Which step is the bottleneck this month?” without instrumenting the LLM calls themselves.

## 5. A Concrete End‑to‑End Example: Automated PR Review

**Goal** – Summarize changes, flag security‑relevant patterns, and suggest tests.

**Agents & Tools**

| Agent | Tool | Prompt Sketch |
|-------|------|---------------|
| DiffFetcher | GitHub API | “Return unified diff for PR #{{pr_number}}.” |
| Summarizer | GPT‑4‑Turbo | “Summarize the diff in ≤150 words, focus on logic changes.” |
| SecurityScanner | Custom regex + CodeQL | “List any SQL injection, XSS, or hard‑coded secret patterns.” |
| TestRecommender | GPT‑4‑Turbo | “Given the diff, propose 3 unit‑test cases with filenames.” |
| Aggregator | Simple Python function | “Combine all outputs into a markdown comment.” |

**Workflow Graph**

```
DiffFetcher → Summarizer → SecurityScanner → TestRecommender → Aggregator → PostComment
```

**Numbers from the last 200 runs**

* Average end‑to‑end latency: 3.2 s
* Success rate (all agents pass validation): 96 %
* Human‑in‑the‑loop interventions: 4 % (mostly low confidence from Summarizer)

## 6. One Honest Trade‑off

**Cost vs. Granularity** – Splitting a task into many tiny agents improves reliability and observability, but each extra LLM call adds token cost and latency. In the PR‑review pipeline, moving from a single‑prompt “do everything” approach to the five‑agent graph raised the average cost per run from **$0.018** to **$0.042**. For high‑volume internal tools the increase is acceptable; for a public‑facing free tier you may need to merge agents or cache intermediate results.

---

### Quick Checklist Before You Ship

- [ ] Every agent has a versioned JSON Schema contract.  
- [ ] Orchestration graph is stored in source control and can be visualized.  
- [ ] Guardrails (schema, token budget, confidence) are unit‑tested.  
- [ ] Observability logs contain `node_name`, `input_hash`, `output_hash`, `latency_ms`.  
- [ ] Cost model is documented and monitored

# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that can be reproduced at any time. Below is the full process, the tools I use, the concrete steps, and the single trade‑off I accept.

## Overview

My workflow consists of five core stages:

1. **Task definition** – a precise, single‑sentence goal.
2. **Prompt engineering** – a template with a fixed token budget.
3. **Execution** – a lightweight API that calls the LLM.
4. **Post‑processing** – parsing, formatting, and error handling.
5. **Observability** – structured logging and simple queuing.

Each stage is implemented with concrete tools and measurable parameters, making the system repeatable and transparent.

## 1. Task Definition

I start by writing a one‑sentence description of the required output, e.g., “Summarize the key points from a 2,000‑word article.” This keeps the scope narrow and avoids ambiguous instructions that would force the agent to guess.

## 2. Prompt Engineering

I use a YAML‑based prompt template stored in a file called `prompt.yaml`. The template looks like:

```yaml
task: "{{task_description}}"
context: "{{relevant_context}}"
instructions: |
  - Read the context carefully.
  - Output exactly three bullet points.
  - Keep each bullet under 30 words.
```

I set the token budget to **150 tokens** for the prompt, which balances quality and cost. The LLM I call (via the OpenAI API) consistently returns the requested format within **150 ms** on average.

## 3. Execution

I expose the workflow through a FastAPI endpoint running on a modest virtual machine with **2 vCPU** and **8 GB RAM**. The request flow is:

1. Receive JSON payload (`task_description`, `relevant_context`).
2. Render the YAML template using Python’s `jinja2` engine (version 3.1.2).
3. Send the rendered prompt to the LLM endpoint with a **500 ms timeout**.
4. Return the LLM response as JSON.

The endpoint processes **up to 12 concurrent requests** without latency spikes, thanks to the built‑in async support of FastAPI.

## 4. Post‑Processing

After the LLM returns the raw text, I:

- Parse the output with a simple regex that looks for the bullet markers (`- `).
- Validate that exactly three bullets are present; if not, trigger a retry with exponential backoff (1 s, 2 s, 4 s).
- Format the bullets into a markdown list and attach a timestamp‑free metadata block (`"prompt_tokens": 120, "response_time_ms": 138`).

## 5. Observability

Every interaction is logged as a single JSON line in a file named `workflow.log`. A typical log entry looks like:

```json
{
  "task": "Summarize article",
  "prompt_tokens": 120,
  "response_tokens": 85,
  "latency_ms": 138,
  "status": "success"
}
```

I rotate the log daily using a `logrotate` cron job, keeping the last 30 files to control size.

## Queuing for Burst Traffic

When I anticipate spikes (e.g., a marketing campaign that will generate many requests), I place the incoming payloads into a Redis list (`rpush workflow_queue`). A separate worker process (`rpop` + `rpush`) pulls items and processes them, ensuring that the API remains responsive. This adds a **~20 ms** overhead per request but prevents request loss.

## Trade‑off

The main trade‑off I accept is **higher

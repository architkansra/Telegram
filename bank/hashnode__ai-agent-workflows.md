# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I stopped treating AI agents like chatbots and started treating them like cron jobs. The first agent I built to extract data from vendor invoices cost me $47 in one afternoon because it kept re-reading the same PDF and hallucinating missing fields. After rewriting it as a strict workflow with hard boundaries, the same task now runs for about $0.18 per invoice and never requires a manual restart.

## What I mean by an agent workflow

An agent workflow is not just an LLM with a prompt. It is a state machine where an LLM decides which tool to call next, executes that tool, observes the result, and then decides again—until a completion condition is met or a hard limit is hit.

The loop looks like this:

1. **Trigger**: An event starts the run (a new file in a folder, a webhook, a scheduled timer).
2. **Plan**: The agent writes a short plan for the current step.
3. **Act**: It calls exactly one tool (search, database query, calculator, email sender).
4. **Observe**: It reads the tool output and updates its internal state.
5. **Decide**: It either calls another tool, asks for human input, or finishes.

I cap every run at five decision loops. If the agent has not finished by then, it stops and flags the item for manual review.

## The stack I use

For production workflows I use Python with a state-graph library, the OpenAI API, PostgreSQL to persist run state, and Redis to prevent duplicate executions. I keep the LLM temperature at 0.2 for deterministic tool selection and set a 20-second timeout on every LLM call so a hung model cannot block the whole queue.

## A concrete example: invoice processing

Here is the exact flow I run for incoming invoices:

**Step 1: Define the state schema**
```python
class InvoiceState:
    file_path: str
    extracted_fields: dict
    confidence: float
    attempt_count: int
    status: str  # "pending", "review", "complete", "failed"
```

**Step 2: Set hard limits**
- Maximum 4 tool-calling loops per invoice.
- Confidence threshold: 0.85. Anything lower routes to a human queue.
- Total token budget: 3,000 tokens per invoice.

**Step 3: Persist state after every step**
I write the state to PostgreSQL after each tool call. If the process crashes mid-run, the next worker picks up exactly where it left off instead of re-extracting from scratch.

**Step 4: Add a gate for low confidence**
When `confidence < 0.85`, the workflow pauses and writes a review task to a dashboard. The agent does not guess at missing invoice numbers or tax totals.

**Step 5: Terminate cleanly**
On completion, the workflow writes the extracted data to the accounting system and archives the source PDF. On failure, it sends an alert with the last known state so I can debug without replaying the whole run.

## One honest limitation

These workflows are non-deterministic. The same input can produce a different tool-calling sequence on a different day, which makes end-to-end testing harder than with a standard script. I mitigate this by logging every LLM call and tool response, but I still cannot guarantee byte-for-byte identical runs. For financial or legal processes, I always keep a human review step before any money moves.

## How to start without overengineering

1. Pick one repetitive task that takes under ten minutes manually.
2. Write the task as a linear script first, without any agent logic.
3. Identify the one step that requires judgment (reading unstructured text, deciding priority,

# AI agent workflows

# Running AI Agent Workflows Without Babysitting Them

I stopped treating AI agents like chatbots and started treating them like background jobs. That shift changed everything.

A chatbot waits for a user to type, replies, and forgets. An agent workflow takes an event, decides what to do, calls tools, checks the results, and repeats until a condition is met. I run mine unattended, usually triggered by a file upload, a webhook, or a cron schedule.

Here is the pattern I use, the tools I have wired together, and the one trade-off I accept every time.

## The skeleton I build around

Every agent workflow I deploy follows the same five parts:

1. **Trigger** – An S3 object created, a webhook payload, or a scheduled job.
2. **State store** – A Postgres row with `workflow_id`, `status`, `attempt_count`, `last_error`, and `context_jsonb`. Statuses are `queued`, `running`, `waiting_human`, `completed`, `failed`.
3. **Planner** – An LLM call that reads the current state and emits the next tool call or a final answer. I set temperature to `0.1` and cap output tokens at `512`.
4. **Executor** – A sandboxed function that runs the tool (API call, database query, shell command) and writes the result back to the state store.
5. **Guardrails** – A hard timeout of `300` seconds per agent turn, a maximum of `3` retries with exponential backoff (`2s`, `4s`, `8s`), and a circuit breaker that pauses the workflow after `5` consecutive failures.

I orchestrate this with Python and LangGraph, but the same logic works in CrewAI, AutoGen, or a plain state machine if you prefer fewer dependencies.

## A workflow I actually run: invoice intake

One of my first production agent workflows processes vendor invoices. Here is the step-by-step:

**Step 1: Ingest.** A PDF lands in an S3 bucket. A Lambda function writes a row to Postgres and enqueues the workflow.

**Step 2: Extract.** The agent calls an OCR service (I have used Tesseract locally and Azure Form Recognizer in the cloud). It dumps raw text into the `context_jsonb` column.

**Step 3: Parse.** The planner LLM receives the raw text and a JSON schema for invoice fields (`vendor_name`, `invoice_number`, `amount`, `due_date`, `line_items`). It returns a structured JSON object. I validate the JSON against the schema before proceeding.

**Step 4: Cross-check.** The executor queries our accounting API for the `vendor_name`. If the vendor does not exist, the agent flags `needs_review` and posts a message to a Slack channel with a link to the review UI.

**Step 5: Confidence gate.** If the LLM extraction confidence is below `0.9`—which I estimate from token logprobs or a secondary validation prompt—the workflow pauses for human approval. Above `0.9`, it posts the invoice to the accounting system via API.

**Step 6: Close.** The executor marks the row `completed` and archives the PDF. If any step throws an unhandled exception, the retry logic fires. After `3` failed attempts, the row goes to `failed` and an alert goes to PagerDuty.

I track two numbers closely: the auto-approval rate and the cost per invoice. My auto-approval rate sits around `78%`. The rest go to a human queue. Token cost averages `0.04` to `0.09` per invoice depending on document length.

## Guardrails I never skip

-

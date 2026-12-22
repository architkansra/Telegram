# AI agent workflows

# Building AI Agent Workbreaks That Actually Run

The first agent I put in production sent the same invoice reminder to a client seventeen times. It looped because I treated an LLM like a deterministic function and forgot to track whether the action had already completed. Since then, I have rebuilt my agent workflows around state, idempotency, and hard boundaries instead of hoping the model behaves.

Here is how I design them.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph where nodes are LLM calls or tool executions, and edges are decisions based on output. Unlike a simple prompt chain, an agent can choose which tool to call, decide when to stop, and recover from errors. The difference between a demo and something I trust in production is usually how much of that graph I control versus how much I leave to the model.

## The stack I use

I keep the stack boring so failures are easy to trace.

- **Language:** Python
- **Validation:** Pydantic models for every input and output between nodes
- **State:** Redis for short-term memory with a TTL, PostgreSQL for audit logs and idempotency keys
- **Models:** API-based LLMs with structured output modes where available
- **Orchestration:** A lightweight custom state machine rather than a heavy framework, so I can step through each node manually during debugging

## A concrete workflow example

I run a lead-qualification workflow that looks like this:

1. **Ingest.** A webhook receives a form submission. I generate an idempotency key from the submission ID and write a pending record to PostgreSQL.
2. **Enrich.** A tool queries the CRM for existing contact data. If the CRM is down, the node fails after three retries with exponential backoff and moves to a dead-letter queue.
3. **Score.** An LLM receives the form data and CRM context. I set temperature to `0.2` and ask for a JSON object with a score from 1 to 100 and a short rationale. Pydantic validates the shape before anything else runs.
4. **Branch.** If the score is above 70, the workflow proceeds. Otherwise, it writes "not qualified" to the log and ends.
5. **Draft.** A second LLM call at temperature `0.7` writes a personalized email. I cap output at 400 tokens to control cost and latency.
6. **Human gate.** The draft and score go to a Slack message with Approve and Reject buttons. The workflow pauses here. State lives in Redis with a 24-hour TTL.
7. **Send.** If approved, a tool sends the email through an SMTP provider and marks the record complete. If rejected or expired, the record is archived and a notification goes to the sales channel.

I budget roughly `$0.50` per full run and set a hard timeout of `30` seconds per LLM call. If a node exceeds that, the workflow aborts and alerts me.

## Error handling and loops

Agents fail in ways regular code does not. A tool might return malformed JSON, or the LLM might refuse to answer. I handle this with three layers:

- **Schema validation.** Every tool output is validated before it reaches the next node. Invalid output triggers a retry with a corrected prompt.
- **Circuit breaker.** After five consecutive failures in a single node, the workflow stops and pages me. I do not let an agent retry endlessly.
- **Human checkpoints.** Any action that sends email, writes to a database, or spends money requires explicit approval. The agent proposes; a person disposes.

## One honest limitation

The biggest trade-off is non-determinism. Give the same input to the same workflow twice, and you can get two different

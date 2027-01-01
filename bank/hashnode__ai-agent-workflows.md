# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

The first agent workflow I deployed to production cost me a weekend of debugging because it forgot its own context halfway through a task. It had read a CSV file, summarized three rows, then stopped mid-loop with no error message and no way to resume. Since then, I have rebuilt my approach around state, retries, and hard boundaries between planning and execution.

An AI agent workflow, in my setup, is a sequence of deterministic steps orchestrated around one or more language model calls. The model does not run the business logic; it decides which step to take next, formats inputs for tools, and interprets outputs. Everything else—scheduling, state storage, logging, and error handling—is handled by code I wrote.

Here is the pattern I use now, with the specific tools and numbers I work with.

## The stack I standardize on

- **Language:** Python 3.11+
- **Orchestration:** LangGraph or a lightweight custom state machine built on SQLite. I prefer SQLite because it is serverless, survives restarts, and lets me query workflow history with SQL.
- **Models:** I route tasks between two providers. Cheap, fast calls go to one model; complex reasoning goes to another. I do not hardcode model names in the workflow logic. Instead, I use a config file that maps task types to model endpoints.
- **Queue:** Redis for scheduling and retries. If a step fails, it gets three automatic retries with exponential backoff before moving to a dead-letter queue.
- **Observability:** Structured JSON logs written to a file, plus a simple dashboard that reads from the SQLite state table. I track step duration, token count, and whether a human had to intervene.

## A concrete workflow example

I run a pipeline that ingests vendor invoices, extracts line items, flags anomalies, and drafts approval emails. It runs without human intervention for about 90 percent of invoices. The other 10 percent go to a review queue.

The workflow has five steps:

1. **Ingest** — Pull a PDF from a secure folder. Verify it is under 10 MB and under five pages. Reject anything else immediately.
2. **Extract** — Send the PDF text to a model with a strict JSON schema. The model returns vendor name, invoice number, line items, total, and due date. I validate the JSON against the schema before proceeding. If validation fails, the step retries once with a corrected prompt.
3. **Cross-check** — Compare the extracted total against the purchase order stored in my database. Flag any difference greater than 2 percent.
4. **Draft** — Generate a plain-text approval email. The model sees the invoice data, the PO match result, and a list of flagged items. It outputs a subject line and body.
5. **Route** — If no anomalies were found, send the draft to my outbox folder. If anomalies exist, write the draft and the flag to a review table and notify me.

Average run time: 45 seconds per invoice. Average cost: roughly $0.08 to $0.14 per invoice, depending on document length and which model handles extraction.

## State management is the part that breaks most

Early versions of my workflows treated each model call as independent. That fails the moment a task spans more than one message. I now store a workflow state object after every step. The object contains:

- `workflow_id`: UUID
- `step`: current step name
- `status`: pending, running, completed, failed
- `context`: a dictionary of extracted data so far
- `attempts`: integer counter for retries
- `last_error`: string, null if successful

Before starting step N, the orchestrator loads the state

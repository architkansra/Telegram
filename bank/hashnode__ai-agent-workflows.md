# AI agent workflows

# Building AI Agent Workflows That Run Unattended

I stopped treating AI agents like chatbots and started treating them like scheduled jobs. The difference is that a chatbot waits for a person to type, while a workflow needs to start on its own, handle errors without supervision, and stop when it is done. I have been running these in production for internal operations, and the pattern below is what I use to keep them reliable.

## The pattern I use

Every agent workflow I build follows five stages:

1. **Trigger** – An event starts the run. This can be a webhook, a cron schedule, or a new row in a database.
2. **Planner** – The model looks at the input and writes a short list of steps. It does not execute anything yet.
3. **Executor** – A separate process carries out each step using tools: API calls, database queries, file reads, or emails.
4. **Verifier** – Another model or a rule-based check confirms the result matches expectations before moving on.
5. **Memory** – The run writes its state to a database so it can resume if interrupted.

I keep the planner and executor in different functions. The planner never touches production systems, and the executor never makes strategic decisions. That separation prevents the agent from inventing actions on the fly.

## Tools and numbers I use

- **Language:** Python
- **Orchestration:** LangGraph or a lightweight state machine built on top of PostgreSQL
- **Model API:** OpenAI or Anthropic, depending on which model is cheaper for the task
- **State store:** PostgreSQL with JSONB columns for run history
- **Isolation:** Docker containers with no network access to internal services unless explicitly allow-listed
- **Timeout:** 60 seconds per tool call, 10 minutes per full run
- **Retries:** Maximum of three attempts per step, with exponential backoff starting at two seconds
- **Tool-call limit:** Five calls per run. If the agent needs more, it hands off to a human.

These numbers are not arbitrary. I set them after runs that looped forever or burned through API credits because the model kept retrying the same failed call.

## Concrete example: invoice intake

Here is a simplified workflow I use for processing vendor invoices sent by email.

1. A new email arrives with a PDF attachment.
2. The trigger saves the PDF to object storage and inserts a row into the `runs` table with status `pending`.
3. The planner reads the email subject and body, then decides whether the document looks like an invoice, a receipt, or spam.
4. If it is an invoice, the executor extracts text using a PDF parser, then calls a validation tool that checks the vendor name and total amount against the purchase-order table.
5. The verifier compares the extracted total to the PO total. If they match within a two-percent tolerance, the run marks the invoice as `approved`. If not, it sets status to `flagged` and creates a ticket in the accounting queue.
6. The run writes the final status and all extracted fields back to PostgreSQL.

Pseudocode for the executor step:

```python
def execute_step(step, context):
    if step.name == "extract_text":
        return pdf_parser.extract(context["file_url"])
    
    if step.name == "validate_po":
        po = db.query(
            "SELECT * FROM purchase_orders WHERE vendor = %s",
            [context["vendor"]]
        )
        if not po:
            raise ValidationError("No matching purchase order")
        return po
    
    raise UnknownStepError(step.name)
```

The executor does not decide what to do next. It returns data or raises an error, and the orchestrator routes to the verifier or to an error handler.

## Guardrails I set

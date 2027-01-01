# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

I started automating small tasks with single LLM prompts, but quickly hit a wall. A prompt can summarize an email or draft a reply. It cannot reliably read an inbox, check a calendar, verify a database record, and send a follow-up without human intervention. That gap is where agent workflows come in.

A single prompt is stateless. An agent workflow is a loop with memory. I treat it like a very junior employee who can read and write well but needs a strict checklist, a supervisor, and a hard stop.

## The pattern I use

Every unattended workflow I run follows four blocks:

1. **Trigger.** A webhook, a cron job, or an inbox poll starts the run. I never let an agent start itself without an external event.
2. **Planner.** An LLM receives the goal and available tools, then outputs a JSON plan: a list of subtasks, arguments, and expected result types.
3. **Executor.** A runtime steps through the plan. Each subtask calls a tool—a search API, a database query, an email send, or another LLM prompt. Results are written to a shared scratchpad.
4. **Router.** A second LLM or a rule-based guard checks the executor output. It either approves the result, sends the plan back for a retry, or halts the run and flags a human.

I add two layers around this loop. Short-term memory holds the last five turns so the agent does not repeat itself. Long-term memory is a vector store of past successful cases, used only for retrieval, not for decision-making.

## A concrete example: invoice intake

I run a workflow that processes vendor invoices. Here is the actual sequence:

- **Trigger:** A new message arrives in a shared mailbox with a PDF attachment.
- **Extract:** A document parser turns the PDF into text. Cost is about $0.01 per page.
- **Parse:** An LLM extracts vendor name, invoice number, line items, and total amount into JSON. I limit this call to 1,000 output tokens.
- **Validate:** A script compares the extracted total against the purchase order in my database. Mismatches over $5.00 go to a human queue.
- **Route:** If valid, the JSON is posted to the accounting system via API. If invalid, the workflow sends a templated email to the vendor requesting a corrected invoice.

I cap retries at three attempts per invoice. If the parser fails three times, the item is archived for manual review. On average, this handles about 70 percent of incoming invoices without human touch.

## Tools I have used

I have built this with LangGraph for orchestration, n8n for the trigger and API glue, Pinecone for long-term memory, and OpenAI or Anthropic models for planning and routing. The specific stack matters less than the boundaries between blocks. Swap the model provider or the vector database; keep the planner-executor-router separation.

## One honest limitation

These workflows are non-deterministic. The same input can produce a different plan on a different run, especially when the planner chooses tool arguments. I treat every agent workflow as a probabilistic process, not a guaranteed script. That means I never connect an agent to a destructive action—deleting records, issuing refunds, or changing passwords—without a human approval step in the middle. The trade-off is speed versus safety: the more autonomy I give the agent, the more monitoring I have to build around it.

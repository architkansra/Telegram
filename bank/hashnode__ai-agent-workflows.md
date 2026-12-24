# AI agent workflows

# How I Run AI Agent Workflows Without Babysitting Them

I used to spend Thursday mornings copying rows from a vendor dashboard into a spreadsheet, matching them against purchase orders, and emailing discrepancies to our finance contact. It took about ninety minutes every week. I replaced that routine with an AI agent workflow that runs on a schedule and only interrupts me when something breaks.

Here is how I built it, the specific numbers I use, and the trade-off I accept.

## What I mean by an agent workflow

A single prompt that returns an answer is not an agent workflow. An agent workflow is a loop: the model proposes an action, a tool executes it, the result comes back, and the model decides what to do next based on that result. It repeats until a condition is met or a hard limit is hit.

In my case, the agent monitors an inbox, parses attached invoices, compares line items to a database, and drafts an email when it finds a mismatch. If everything matches, it files the invoice and sends no message at all.

## The stack I actually use

- Python 3.11 as the orchestration layer
- A large language model accessed through an API (I keep the provider abstracted because I rotate them based on cost and latency)
- SQLite for persistent state and short-term memory
- Three exposed tools: `read_inbox`, `parse_pdf`, and `send_draft_email`
- A cron trigger that fires once per business morning

I do not use a heavy orchestration framework. I wrote the loop myself in about 200 lines of Python because I needed full visibility into every tool call and every model response.

## The loop, step by step

1. **Initialize state.** Load the last run ID from SQLite. Set iteration counter to zero. Set maximum iterations to five.
2. **Fetch input.** Call `read_inbox` for unread messages with attachments from the vendor domain.
3. **Parse.** For each attachment, call `parse_pdf` to extract line items, totals, and dates.
4. **Compare.** The model reads the extracted text and queries the purchase-order table in SQLite. It returns either `match` or `mismatch` with a confidence score.
5. **Act.** If `mismatch` and confidence is above 0.85, call `send_draft_email` with the discrepancy details and wait for my approval before sending. If confidence is below 0.85, flag the item for manual review.
6. **Record.** Write the result to SQLite, mark the email as read, increment the iteration counter, and return to step 2 if more items remain.
7. **Halt.** Stop after five iterations or after sixty seconds of total runtime, whichever comes first.

I set the model temperature to 0.1 for this workflow. Determinism matters more than creativity here.

## Memory and state

The agent does not remember everything forever. I keep the last ten turns in the context window and summarize older turns into a SQLite table called `workflow_memory`. Before each run, the agent loads the summary of the previous run so it knows which invoices were already processed. This prevents duplicate emails if the cron fires twice by accident.

## Error handling that keeps me asleep

The most important rule I coded is the repetition guard. If the agent calls the same tool with the same arguments twice in a row without making progress, it halts and writes an alert to a log file. Without this, an agent can get stuck in a loop—retrying a failed API call, for example—and burn through tokens and time while I am in another meeting.

I also enforce a thirty-second timeout on any individual tool call. If `parse_pdf` hangs on a malformed file, the workflow moves on and flags that file for manual inspection instead of freezing the whole run.

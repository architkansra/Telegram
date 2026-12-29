# AI agent workflows

# My Pattern for Building AI Agent Workflows That Run Unattended

I once left an agent workflow running overnight to triage a backlog of support tickets. It processed 84 tickets before stalling at 3 a.m. because one tool call returned a malformed JSON blob and the loop had no recovery path. I rewrote it the next morning with a hard boundary: every agent gets exactly three attempts per tool call, a 30-second timeout, and a human review step before any write operation touches production data. That version has run unattended for months.

Here is how I structure these systems, the tools I reach for, and the one trade-off I accept every time.

## What I mean by an agent workflow

To me, an agent workflow is not a single prompt with a fancy name. It is a directed graph where a language model decides which tool to call next, executes that tool, observes the result, and then decides again. The loop repeats until a completion condition is met or a safety limit is hit.

The critical difference between a script and an agent workflow is non-determinism. The same input can produce a different tool sequence on the second run. Your architecture must account for that, or you will debug phantom failures at odd hours.

## The graph I keep coming back to

I build most workflows around four nodes:

1. **Planner** — Reads the input and emits a ordered list of sub-tasks.
2. **Executor** — Picks the first unfinished sub-task, selects a tool, and calls it.
3. **Validator** — Checks the tool output against a schema or expected shape. If invalid, it routes back to the executor with the error message.
4. **Reviewer** — Reads the accumulated state and either marks the task complete or sends it back to the planner with a correction note.

I cap the total loop at eight iterations. Without a hard stop, a misconfigured agent can burn through context and budget chasing its own tail.

## A concrete example: document ingestion

I built one workflow to ingest unstructured PDFs, extract line items, and insert them into a spreadsheet. The steps look like this:

- **Step 1:** The planner splits the document into pages and assigns each page a priority.
- **Step 2:** The executor calls a text-extraction tool on the highest-priority page.
- **Step 3:** The validator confirms the extracted text contains a currency pattern and a date. If not, it retries with a different extraction prompt.
- **Step 4:** A second executor passes the clean text to a structured-extraction tool that returns JSON.
- **Step 5:** The reviewer compares the JSON against the previous page’s output to catch duplicates. If clean, it appends the row to the spreadsheet and moves to the next page.

I run this with a concurrency limit of three pages at once. Any higher and the model starts confusing context between documents.

## The stack I use

- **Framework:** LangGraph, because it lets me define the graph in Python and persist state between steps.
- **Model:** A chat-completion model with function calling enabled and a context window large enough to hold the full conversation history plus the current document chunk.
- **Tools:** A PDF parser, a spreadsheet writer, and a small Python sandbox for calculations. Each tool returns either structured data or a standardized error object.
- **State:** A SQLite database that stores the graph state after every node. If the process crashes, I can resume from the last committed node instead of restarting.

I do not give the agent direct write access to production databases. It proposes changes; a separate, non-agent script applies them after a manual approval step.

## The honest trade-off

The biggest limitation is observability. When an agent chains four tool calls together, a single hallucinated argument in step two corrupts step three, and the logs only

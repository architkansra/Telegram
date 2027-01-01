# AI agent workflows

# Building AI Agent Workflows That Actually Run

I spent three hours watching an agent loop between two tools because I forgot to set a maximum iteration cap. It kept calling a web search, getting the same result, and feeding it back into a summarizer. The run burned through tokens and never returned an answer. That is the day I learned that an AI agent workflow is not just a chain of prompts. It is a controlled graph with boundaries, retries, and an exit strategy.

Here is how I build them, the tools I use, and where they break.

## What I mean by agent workflow

A single prompt is a stateless request. You send text, you get text. An agent workflow is different. The model can decide which tool to call, inspect the result, and decide what to do next. It can branch, loop, and hand off to a human.

In practice, I treat every workflow as a directed graph. Nodes are either LLM calls or deterministic tools. Edges are conditional logic: "if the extraction confidence is below 0.8, route to human review; otherwise, proceed to database write."

## The stack I keep coming back to

I do not chase every new framework. I use a small, repeatable set:

- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained control over state (LangGraph) or a faster role-based setup (CrewAI).
- **Models:** One fast, cheap model for routing and classification; one larger model for synthesis and judgment. I route simple classification to the smaller model to keep cost and latency down.
- **Memory:** Redis for short-term conversation state; PostgreSQL with JSONB for long-term checkpoints so a workflow can resume after a failure.
- **Tools:** A PDF parser, a SQL runner, a headless browser for web retrieval, and a calculator. Every tool returns structured JSON, never free text, so the next node can parse it reliably.
- **Observability:** LangSmith or a custom logging wrapper that records every tool call, input, output, and token count.

## A concrete workflow: vendor invoice intake

This is a workflow I run in production. It processes incoming invoices and decides whether they can be paid automatically.

**Step 1: Ingest and parse.** An email arrives with a PDF attachment. A deterministic script extracts raw text from the PDF. No LLM is involved here because layout extraction is cheaper and more reliable with a dedicated parser.

**Step 2: Extract fields.** The raw text goes to an LLM with temperature set to 0.2. The prompt asks for vendor name, invoice number, total amount, due date, and line items. I constrain the output to JSON schema so I can validate it immediately.

**Step 3: Cross-reference.** A SQL tool checks the vendor name and invoice number against the accounts payable database. If the invoice already exists, the workflow stops and logs a duplicate.

**Step 4: Validate.** The extracted amount is compared to the purchase order on file. If the difference is more than 2 percent, the workflow flags it for human review. If it matches, it proceeds.

**Step 5: Execute or escalate.** For matches under a preset threshold, the workflow creates a payment draft in the accounting system. For anything above the threshold or with mismatches, it posts a summary to a Slack channel and waits for manual approval.

**Step 6: Log and archive.** Every decision, tool response, and LLM token count is written to PostgreSQL. If the workflow fails at step 4, it can resume from that exact checkpoint without re-parsing the PDF.

## Error handling and loops

Agents fail in predictable ways: timeouts, rate limits, hallucinated tool arguments, and infinite loops. I defend against all four.

- **Max iterations:** I set a hard cap of

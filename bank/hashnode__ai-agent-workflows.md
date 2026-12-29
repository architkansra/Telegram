# AI agent workflows

# Building AI Agent Workflows That Run Without Supervision

I stopped treating AI agents like chatbots and started treating them like junior engineers. That meant giving them a clear job description, a set of tools, and permission to act without asking me for approval at every step. The result was a workflow that processes documents, validates data, and writes records to a database while I sleep.

## What an agent workflow actually is

An agent workflow is a directed graph. Each node is an LLM call with access to tools—web search, SQL queries, file writers, API clients. Edges decide where to go next based on the output. Unlike a simple prompt chain, the system can loop back, retry, or branch to a different agent when something goes wrong.

I use LangGraph for orchestration, the OpenAI API for reasoning, and PostgreSQL with pgvector for state and memory. Everything runs in a Docker container so the environment is identical whether I am testing locally or running it on a server.

## A concrete workflow I run

The workflow I use most often ingests vendor invoices, extracts line items, validates them against purchase orders, and exports approved items to an accounting system. It has three agents:

1. **Parser agent** – Reads a PDF or image, extracts vendor name, invoice number, line items, and totals. Outputs structured JSON.
2. **Validator agent** – Compares extracted totals against the purchase order in the database. Flags mismatches over 2 percent.
3. **Exporter agent** – Writes validated records to the accounting API. If the API returns an error, it retries up to two times before escalating.

Each agent has a 300-second timeout. The whole workflow averages 90 seconds per document and costs roughly $0.12 in API tokens per run. In a batch of 100 documents, about two fail validation and require manual review.

## Steps to build one

First, define the state schema. I use a TypedDict in Python that tracks the document ID, raw text, extracted fields, validation status, and error messages. This state object is passed between nodes, so every agent knows what happened before.

Second, write node functions. Each node is a plain Python function that takes the state, calls the LLM with a system prompt and tool definitions, and returns an updated state. For example, the parser node sends the document text to the model with instructions to return JSON only, no markdown fences.

Third, add conditional edges. After the validator runs, the graph checks the validation status. If "approved," it routes to the exporter. If "flagged," it routes to a human-review queue. If "error," it loops back to the parser with a retry counter incremented.

Fourth, set up a checkpointer. LangGraph can save state after every step, which means if the process crashes, it resumes from the last node instead of starting over. I store checkpoints in PostgreSQL.

Fifth, deploy as a container. I expose a webhook that accepts a document URL, triggers the graph, and returns a job ID. A separate worker polls for completion.

## One honest limitation

Debugging is harder than with regular code. Because the LLM chooses which tools to call and what arguments to pass, two runs with the same input can take different paths. I cannot reproduce a bug by running the same function twice. I mitigate this by logging every prompt, every tool call, and every LLM response to a database, then replaying traces to see where the reasoning went off track. You have to accept that some failures are non-deterministic and design your monitoring around observability rather than repeatability.

If you build workflows this way, the agent stops being a demo and starts being infrastructure.

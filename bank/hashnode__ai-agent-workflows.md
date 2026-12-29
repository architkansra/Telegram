# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I spent three months debugging a workflow where an agent kept rewriting the same SQL query. It would plan, execute, fail, plan again, and loop until I killed the process. That taught me the difference between a single LLM call and an actual agent workflow: structure, state, and failure handling.

Here is the pattern I use now, with the specific tools, numbers, and trade-offs I have lived with.

## What I mean by an agent workflow

To me, an agent workflow is not just "prompt an AI and get an answer." It is a directed graph where one component decides what to do, another carries it out, and a third checks the result before the process ends. I keep humans out of the loop for routine runs, but I build in checkpoints so a human can step in when something breaks.

My standard layout has three node types:

1. **Planner** — takes the input and writes a step list.
2. **Executor** — runs one step, usually calling an API, querying a database, or transforming a file.
3. **Verifier** — checks the output against a rule or rubric and returns pass, fail, or retry.

If the verifier fails, the graph routes back to the executor with the error message attached. I cap retries at three attempts per step. After that, the workflow pauses and flags the item for manual review.

## The stack I actually use

I build in Python because most of the agent libraries I trust have mature Python bindings. My current stack looks like this:

- **LangGraph** for defining the state machine and edges between nodes
- **PostgreSQL** with the `pgvector` extension for storing checkpoints and long-term memory
- **Redis** for short-term session state that expires after twenty-four hours
- **OpenAI** for the planner and verifier, using a smaller model for classification and a larger one for planning
- **Sentry** for error tracking when a node crashes mid-run

I do not use a no-code orchestrator for the core logic. Visual builders are fine for demos, but I need to version-control the graph, write unit tests for individual nodes, and trace exactly why a run failed. Code gives me that.

## A concrete example: invoice intake

I run a workflow that ingests vendor invoices, extracts line items, matches them to purchase orders, and flags discrepancies. Here is how the nodes break down:

1. **Ingest node** — receives a PDF, runs OCR, and dumps raw text into a PostgreSQL table. Cost: about $0.02 per document.
2. **Extractor node** — an LLM reads the raw text and returns JSON with vendor name, invoice number, date, and line items. I use a temperature of 0 and a strict JSON schema. Cost: about $0.04 per document.
3. **Matcher node** — queries the purchase-order database and compares totals. If the difference is under 2 percent, it auto-approves. If not, it routes to the verifier.
4. **Verifier node** — a second LLM call reviews the mismatch context and either approves with a note or rejects for human accounting review.

Across a thousand invoices, this costs roughly $60 in API fees and completes about 880 without human intervention. The remaining 120 go to a queue where someone spends two minutes reviewing each. That trade-off is worth it for us, but it means I still need a person on payroll.

## State management and memory

Agents forget unless you give them memory. I store two kinds:

- **Short-term**: the current run's state (what step we are on, what the previous tool returned, how many retries remain). This lives in Redis with a

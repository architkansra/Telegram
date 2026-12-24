# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

The first agent I deployed to production sent 47 identical emails to one customer before I caught it. It had parsed a support ticket, decided the issue was unresolved, and looped its retry logic forever. That mistake taught me the difference between an LLM chatbot and an agent workflow.

A chatbot answers a question and stops. An agent workflow takes a goal, chooses which tools to use, executes them in sequence, checks the results, and decides whether to continue or stop. I have been running these in production for internal operations and client reporting. Below is the exact skeleton I use, a concrete example, and the trade-off I accept every time I ship one.

## What separates a workflow from a prompt chain

Most people start by chaining prompts: ask the model to draft something, ask it to critique it, ask it to finalize. That is linear and fragile. An agent workflow is non-linear. It has a planner that decides the next step based on what just happened, not what was hardcoded in step two.

The workflows I build always include five parts:

1. **Trigger**: An event that starts the run (webhook, cron job, or new row in a database).
2. **Planner**: A model call that reads the current state and emits the next action.
3. **Tool layer**: Discrete functions the agent can call—searching a database, sending an email, querying an API, reading a PDF.
4. **Memory/state**: A store (usually Postgres or Redis) that keeps track of what has already been done so the agent does not repeat itself.
5. **Validator**: A hard rule or second model call that checks whether the output meets the success criteria before the workflow ends.

Without the validator, the agent keeps "improving" forever. Without memory, it repeats actions. Without tools, it is just a long prompt.

## A real example: processing vendor invoices

I built a workflow that ingests vendor invoices, extracts line items, matches them against purchase orders, and flags exceptions for human review. Here is the stack I used:

- **Orchestration**: Python with an agent framework (LangChain or LlamaIndex; both work)
- **Model**: A frontier LLM accessed via API
- **Document parsing**: A local PDF text extractor
- **Matching logic**: SQL queries against a purchase-order table
- **Notifications**: Slack webhook and email
- **State**: PostgreSQL

Typical run metrics from my logs:

- **Average runtime**: 14 seconds per invoice
- **Token usage**: roughly 6,000–9,000 tokens per run
- **Cost**: about $0.12–$0.18 per invoice at the rates I was charged
- **Auto-resolution rate**: 78% matched and filed without human intervention
- **Exception rate**: 22% routed to a human queue

The workflow does not simply extract text. It reads the invoice, queries the PO number, compares line-item totals within a 2% tolerance, and if the numbers do not match, it drafts a message to the vendor and pauses for approval.

## How I build one, step by step

### Step 1: Define the exit condition before writing any agent logic

I start by writing down what "done" looks like. For the invoice workflow, done means either a successful match logged to the database or a clear exception reason written to a review queue. If I cannot define the exit condition, I do not build the agent. I write a deterministic script instead.

### Step 2: Map tools to strict function signatures

Every tool the agent can call gets a rigid schema: name, description, required parameters, and return type. I do not let the agent invent parameters

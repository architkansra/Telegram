# AI agent workflows

# Building AI Agent Workflows That Run Unattended

I stopped building single-prompt bots and started building agent workflows when I realized a chatbot could answer questions but could not update a spreadsheet, send a Slack message, or follow up three days later. A workflow changes that. It strings together multiple model calls, tools, and decision points so the system can complete a multi-step job without a person watching every turn.

Here is how I build them, what I use, and where they break.

## What I mean by an agent workflow

A single agent takes an input and returns an output. A workflow gives that agent memory, tools, and a graph of possible paths. In practice, that looks like a directed graph: node A parses an email, node B decides if it needs research, node C writes a draft, and node D sends it only if a confidence score clears a threshold.

I treat the large language model as the reasoning engine, not the entire application. The model decides what to do; code handles the side effects.

## The stack I actually use

I do not chase every new framework. I stick to a small set of tools I can debug at 2 a.m.

- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained state control (LangGraph) or role-based agent collaboration (CrewAI).
- **Models:** GPT-4o-mini for classification and routing, Claude 3 Sonnet for writing and synthesis. I route cheap tasks to the cheap model.
- **Triggers and glue:** n8n for webhook ingestion and HTTP calls to external APIs.
- **State:** PostgreSQL with JSONB columns. I save every step’s input and output so I can replay a failed run.
- **Notifications:** Slack webhooks for exceptions; email for final deliverables.

## A concrete workflow: inbound lead qualification

This is a workflow I run in production. It processes form submissions from a website and decides whether a salesperson should get involved.

**Step 1 — Intake.**  
A form submission hits an n8n webhook. The payload contains name, email, company, and a free-text message. I write the raw payload to PostgreSQL with a `status` of `pending`.

**Step 2 — Classification.**  
A classifier agent reads the message and assigns one of four labels: `sales`, `support`, `partnership`, or `spam`. It also extracts a budget range if mentioned. I use GPT-4o-mini here. Cost is roughly $0.001 per run. Latency is about two seconds.

**Step 3 — Enrichment.**  
If the label is not `spam`, a second agent queries the company domain through a public API to estimate employee count and industry. It appends this to the database row. This step costs about $0.002 and takes three seconds.

**Step 4 — Routing decision.**  
A routing agent compares the lead score against hardcoded rules: budget over $10,000 and company size over 50 employees goes to `high_priority`. Everything else goes to `nurture`.

**Step 5 — Action.**  
- `high_priority`: Draft a personalized email via Claude, save it as a draft in the CRM, and post a Slack alert to the sales channel.
- `nurture`: Add the contact to a drip campaign list and mark the row as `queued`.
- `spam`: Mark the row as `closed` and notify no one.

Total cost per lead: about $0.004. Total wall-clock time: roughly twelve seconds. I have processed thousands of leads this way with a human touching fewer than five percent.

## Error handling and retries

Agents fail

# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I spent three months automating a client intake process with AI agents. The first version cost $400 in API calls and sent one duplicate invoice. The second version runs for under $12 per month and handles eighty percent of incoming requests without human touch. Here is how I structure agent workflows so they stay deterministic enough to trust.

## What I mean by an agent workflow

An AI agent workflow is not just a chatbot with a fancy prompt. It is a sequence where a model decides which tool to call, executes that tool, observes the result, and decides whether to continue or stop. The workflow layer wraps that loop in guardrails: state storage, retry logic, human approval gates, and cost limits.

Without those guardrails, an agent becomes expensive and unpredictable. With them, it becomes infrastructure.

## The four-stage loop I use

Every agent workflow I build follows four stages:

**Trigger.** Where the work starts. I use webhooks, email inbound, cron schedules, or Slack mentions. The trigger must be explicit; I never let an agent poll indefinitely without a budget cap.

**Context.** What the agent knows before acting. I load customer records, previous tickets, knowledge-base articles, and conversation history into the prompt. I keep context under 8,000 tokens to control cost and reduce hallucination.

**Action.** What the agent can do. I limit each agent to three to five tools. Common tools in my stack include querying Postgres, creating records in Airtable, sending messages via Slack, and running Python code in a sandbox.

**Review.** A checkpoint before irreversible actions. I route anything that writes to a database, sends an email to a customer, or processes a payment through a human approval step or a hard rule-based filter.

## A concrete workflow: support ticket triage

This is a workflow I run in production. It ingests support tickets, categorizes them, and either drafts a response or escalates.

**Tools:** n8n for orchestration, OpenAI GPT-4 for reasoning, Pinecone for vector memory, Postgres for state, Slack for notifications, Gmail for sending.

**Steps:**

1. A webhook receives a new ticket from Zendesk.
2. n8n pulls the customer tier and the last three tickets from Postgres.
3. The agent summarizes the ticket and queries Pinecone for similar resolved cases.
4. If similarity confidence is above 0.85, the agent drafts a reply and saves it to a Gmail draft folder. If confidence is below 0.85, the ticket is flagged for human review in a Slack channel.
5. A human clicks approve or edit in Slack. n8n sends the final message via Gmail and logs the resolution in Postgres.

The whole loop takes under fifteen seconds. The cost per ticket is roughly $0.04 in API calls.

## Tools I actually use

I do not chase every new framework. My stack has stayed stable for over a year:

- **n8n:** Self-hosted workflow orchestration. It handles retries, webhooks, and branching logic better than writing glue code from scratch.
- **LangChain:** Only for the agent reasoning layer. I use it to construct prompts and parse tool outputs, not to manage the entire workflow.
- **Postgres:** State store. Every agent run writes a row with input, output, token count, and status.
- **Pinecone:** Vector memory for semantic search over past tickets and documentation.
- **Slack:** Human-in-the-loop channel for approvals and alerts.

If I were starting today, I would consider CrewAI or AutoGen for multi-agent scenarios, but for single-agent linear workflows, n8n plus a reasoning model is enough.

## One honest limitation

Agents are

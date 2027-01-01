# AI agent workflows

# Building Reliable AI Agent Workflows: A Pattern That Actually Scales

I started automating repetitive research tasks by chaining prompts together. Quickly I realized that a single prompt was not enough. I needed a system that could plan, act, check its own work, and remember context across steps. That is where agent workflows come in.

## What I mean by an agent workflow

An agent workflow is not just a chatbot with a fancy interface. It is a directed graph of LLM calls connected by tools, state, and decision logic. Each node has a specific job, and the output of one node becomes the input of the next.

I think of it as five layers:

1. **Intake** — receives the trigger and normalizes input into a fixed schema.
2. **Planner** — decides which tools to call and in what order.
3. **Executor** — runs tools (search, database queries, API calls) and returns raw results.
4. **Reviewer** — checks output against constraints and requests a retry if something is missing.
5. **Memory** — stores summaries and state so the next run can pick up context.

The state between nodes is strict. I pass a JSON object with required fields, not free-form text. This prevents the chain from breaking when one node changes its formatting.

## The stack I use

For orchestration, I use LangGraph when I need fine-grained control over loops and conditional edges, and CrewAI when I want role-based agents with minimal glue code. For triggering, I route webhooks through n8n so the workflow can start from an email, a form submission, or a database event without me writing custom web servers.

For models, I route by task. Complex reasoning and planning go to a larger model with temperature set to 0.2. Classification, extraction, and simple formatting go to a smaller, cheaper model with temperature 0. I keep a hard limit of 1,000 output tokens on any single node to stop runaway generations from inflating cost.

For memory, I use pgvector when the data is already in Postgres, and Weaviate when I need hybrid search across documents and metadata. I store only summaries and entity references, never full chat transcripts, to keep retrieval fast and context windows clean.

## A workflow I run in production

The most common workflow I build is inbound lead research. Here is the exact sequence:

1. **Webhook intake** — A new lead enters the CRM. The payload includes name, company, and website.
2. **Intent classification** — An LLM categorizes the lead as inbound, outbound, or spam. If spam, the workflow stops.
3. **Research agent** — A search tool queries the company website and LinkedIn. It saves the top three pages to the vector store.
4. **Summarizer** — Reads the saved pages and produces a 150-word brief focused on pain points and tech stack.
5. **Scorer** — Rates lead fit from 1 to 100 based on company size, industry, and whether the brief mentions a problem my service solves.
6. **Draft writer** — Writes a cold outreach email under 100 words, referencing one specific detail from the brief.
7. **Human review gate** — Pushes the draft and score to a Slack channel for approval.
8. **Sender** — If approved within 24 hours, sends the email via API and logs the result back to the CRM.

Each step has a retry policy. If a tool call fails, the executor retries up to three times with exponential backoff before handing off to a fallback node that logs the error and alerts me.

## One honest limitation

Agents are non-deterministic. Give the same input twice and you may get two different outputs, especially when tools are involved. That makes

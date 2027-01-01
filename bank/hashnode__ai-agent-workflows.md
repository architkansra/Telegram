# AI agent workflows

# Building Unattended AI Agent Workflows: A Step-by-Step Guide

The first time I let an AI agent handle inbound support tickets without a human reading every message first, it drafted a refund for a customer who had not actually asked for one. That mistake taught me the difference between a chatbot and a workflow. A chatbot answers a single prompt. An agent workflow chains multiple model calls, tools, and decision gates so the system can act across several steps with minimal supervision.

Here is how I build them, the stack I use, and where I draw the line.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph of LLM-powered steps. Each step can:

- Read input from the previous step or an external system
- Decide which tool to call next
- Write output to a database, API, or messaging platform
- Loop back if a condition is not met

I do not use a single mega-prompt. I split the work into small agents with narrow jobs: one classifies intent, one looks up facts, one drafts a response, and one checks whether the draft is safe to send.

## The stack I standardize on

I keep the toolbox small so I can debug failures quickly.

- **Orchestration:** LangGraph or CrewAI. I prefer LangGraph when I need explicit state and conditional edges; CrewAI when I want role-based agents with less boilerplate.
- **LLM provider:** OpenAI or Anthropic. I route simple classification to a cheaper, faster model and reserve the larger model for drafting and reasoning.
- **Vector database:** Pinecone or Weaviate, depending on whether I want managed infrastructure or self-hosted control.
- **Glue and triggers:** n8n or Make for webhooks and scheduled jobs; custom Python scripts for anything that needs custom logic.
- **Observability:** LangSmith or Helicone for tracing LLM calls, plus structured logs in the application layer.
- **Human-in-the-loop:** A simple approval queue in the internal admin panel, or a Slack message with Approve/Reject buttons.

## A concrete example: support ticket triage and drafting

I run this workflow for a product that receives a few hundred support emails per week. The goal is to reduce first-response time without sending incorrect information to customers.

### Step 1: Ingest and normalize
A webhook receives the email. The workflow strips signatures, quoted reply text, and HTML formatting. It stores the clean body and metadata (sender, ticket ID, timestamp) in a PostgreSQL table. If the sender is not in the customer database, the workflow creates a lead record and pauses for manual review.

### Step 2: Classify intent and priority
A small model reads the cleaned text and returns JSON:

```json
{
  "intent": "billing_dispute",
  "priority": "high",
  "confidence": 0.92,
  "suggested_team": "billing"
}
```

If confidence is below 0.80, the ticket routes to a human queue immediately. Otherwise, it proceeds.

### Step 3: Retrieve relevant context
A retrieval agent searches the vector database for past tickets, product documentation, and refund policy documents related to `billing_dispute`. It returns the top five chunks, ranked by relevance. I keep the context window tight—roughly 2,000 tokens—to limit cost and noise.

### Step 4: Draft the response
A drafting agent writes a reply using the retrieved context. It is instructed to:

- Acknowledge the specific issue
- Quote policy only when directly relevant
- Never invent refund amounts or feature availability
- End with a clear next step or question

The output is saved as a draft, not sent.

### Step 5: Safety and consistency check
A separate reviewer

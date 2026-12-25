# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner’s Guide

The first agent I built looped for forty-seven minutes before I caught it. It was supposed to read three PDFs, extract invoice numbers, and send a summary email. Instead, it kept re-reading the first file, burning through context tokens, until I hard-coded a step counter and killed the process. That failure taught me the difference between a chatbot and a workflow: a chatbot answers; an agent acts, observes, and decides what to do next.

Here is how I build agent workflows that run without babysitting.

## What I mean by an agent workflow

An agent workflow is a loop. A large language model receives a goal, selects a tool from a defined list, executes it, reads the output, and either finishes or picks another tool. The human sets the goal and the guardrails; the agent handles the steps in between.

Without that loop, you just have a prompt with extra steps. With it, you have a system that can query a database, reformat the results, check them against a policy, and escalate exceptions—all without a person clicking “continue” between each task.

## The four layers I always build

Every agent I deploy has the same four parts, regardless of framework.

**1. Model layer**  
I use one model for reasoning and a cheaper, faster model for simple classification when cost matters. I set temperature to zero for deterministic tasks like data extraction, and somewhere between 0.3 and 0.7 for creative steps like drafting copy.

**2. Tool layer**  
Tools are just functions with clear names and strict input schemas. Examples I reuse:
- `search_web(query)` returns top results as text.
- `query_sql(sql_string)` runs a read-only query and returns rows.
- `send_email(to, subject, body)` sends through an SMTP relay or API.
- `read_file(path)` loads local documents.

Each tool returns either data or a structured error. The agent never sees raw stack traces; it sees “error: timeout” or “error: unauthorized” and decides whether to retry or abort.

**3. Memory layer**  
Short-term memory is the conversation buffer for the current run. Long-term memory is a vector store—Pinecone, Weaviate, or ChromaDB—where I save document chunks and previous successful task traces so the agent can reference them later.

**4. Orchestration layer**  
I have used LangGraph, CrewAI, and AutoGen. For simple pipelines, plain Python with a `while` loop works fine. The orchestrator’s only job is to manage state, enforce step limits, and route control back to the model after each tool call.

## Three patterns that actually work

### Linear pipeline
Best for: ETL, report generation, data enrichment.

Step A fetches data. Step B transforms it. Step C sends it somewhere. There is no backtracking. If step B fails, the whole run fails and alerts me.

### Reflexive loop (ReAct)
Best for: Research, troubleshooting, anything where the next step depends on what the previous step returned.

The agent thinks, acts, observes, and repeats. I cap this at eight iterations. Without a hard cap, a confused agent can spiral forever.

### Multi-agent review
Best for: Content creation, code generation, compliance checks.

Agent one drafts. Agent two critiques. Agent three rewrites based on the critique. They share a scratchpad but never edit each other’s output directly. I run this when the cost of a mistake is higher than the cost of three model calls.

## Walkthrough: a document QA agent

I built this to answer questions against a private knowledge base. Here is the exact stack and sequence I use.

**Stack:** Python, LangChain, OpenAI embeddings

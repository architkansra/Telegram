# AI agent workflows

# Building AI Agent Workflows That Run Without Babysitting

I stopped trusting AI agents the moment one of them spent forty-seven dollars in API credits summarizing the same three support emails five times before giving up. It had a goal, access to tools, and zero guardrails. After that, I rebuilt my approach around rigid loops, hard limits, and explicit hand-offs. Here is how I structure agent workflows so they execute unattended without burning through credits or hallucinating actions.

## What I mean by an agent workflow

To me, an agent workflow is not a chatbot. It is a sequence where a large language model decides which tool to call, executes that tool, reads the result, and then decides the next step. The loop continues until a condition is met or a hard stop is reached.

I run mine on a schedule or via webhook. They do not wait for me to type a prompt. They ingest data, act on it, and log the outcome.

## The stack I actually use

I keep the toolbox small so I can debug failures quickly.

- **Orchestration:** n8n for the control flow and webhooks. It handles retries, timeouts, and branching better than writing custom glue code.
- **Agent framework:** LangGraph or CrewAI, depending on whether I need fine-grained state machines or role-based agent teams.
- **LLM:** OpenAI or Anthropic models called directly through their APIs. I set temperature to `0` for extraction and classification, and `0.7` only for drafting text.
- **Memory:** PostgreSQL with pgvector, or Pinecone when I need managed vector search without managing infrastructure.
- **Actions:** Stripe API, Slack API, Gmail API, and Airtable. I never give an agent write access to production databases without a human approval step.

## A concrete workflow: triaging inbound support tickets

This is a workflow I run daily. It processes tickets from a form submission and either drafts a reply or escalates to a human.

**Step 1: Ingest.**  
A webhook in n8n receives the ticket payload: sender email, subject, body, and timestamp.

**Step 2: Classify intent.**  
I send the ticket body to an LLM with a strict system prompt: classify as `billing`, `technical`, `feature-request`, or `spam`. Output must be JSON only. Temperature is `0`. If the model returns anything other than the four allowed keys, the workflow fails and routes to a human queue.

**Step 3: Enrich context.**  
- If `billing`: call the Stripe API to look up the customer’s last invoice and subscription status.  
- If `technical`: query the vector database for past resolved tickets with similar error messages.  
- If `spam`: mark as resolved and stop.

**Step 4: Draft response.**  
An LLM drafts a reply using the ticket text and the enriched context. I limit the draft to 200 tokens to keep it concise.

**Step 5: Confidence gate.**  
The classifier also returns a confidence score. If confidence is above `0.9`, the draft is sent automatically via Gmail API. If below, the draft and context are posted to a Slack channel for a human to approve or edit.

**Step 6: Log.**  
Every step—input, tool call, model output, and final disposition—is written to an Airtable base. This creates an audit trail I can search when something goes wrong.

## Guardrails I never skip

Agents fail in predictable ways, so I build for failure.

- **Iteration cap:** No agent loop runs more than five times. If it has not resolved the task after five tool calls, it stops and escalates.
- **

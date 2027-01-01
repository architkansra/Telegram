# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I debugged a single agent loop for weeks before realizing the model was not the problem. The problem was state. Every time the agent called a tool, it forgot what happened two steps earlier, so it repeated the same search, hallucinated a ticket number, and crashed. Once I treated the workflow as a state machine rather than a chat session, the failure rate dropped from roughly 40 percent to under 5 percent.

Here is the framework I use, with the exact tools, numbers, and failure points I have encountered.

## What an agent workflow actually is

An agent workflow is not just a prompt with a function call. It is a loop of four parts:

1. **Reasoning:** The LLM decides the next action.
2. **Action:** The agent calls a tool, queries a database, or sends an API request.
3. **Observation:** The result comes back as structured data.
4. **Update:** The workflow writes that result into shared state before the next reasoning step.

Without shared state, each step is stateless and the agent cannot recover from mistakes. With it, you can build retry loops, approval gates, and multi-agent handoffs.

## The stack I use

I keep the stack small so I can debug it at 2 a.m.

- **Orchestration:** LangGraph. It lets me define nodes and edges explicitly, including conditional edges for retry logic.
- **LLM:** OpenAI GPT-4 for reasoning tasks; a smaller, cheaper model for classification and formatting.
- **Vector memory:** Pinecone, with a 0.75 cosine similarity threshold for knowledge-base retrieval.
- **State store:** Redis, keyed by workflow ID, with a 24-hour TTL.
- **Glue and triggers:** n8n for webhooks and scheduled jobs; Slack for alerts when a workflow hits a human approval gate.

If I need pure multi-agent conversation without a graph, I use CrewAI. If I need code execution inside the loop, I add AutoGen’s code executor as a tool node.

## A concrete workflow: support ticket routing

This is the workflow I run in production. It processes inbound support tickets and either drafts a reply or escalates to a human.

**Step 1 — Ingest.** n8n receives a webhook from the help desk. It extracts the ticket ID, customer email, subject, and body, then writes them to Redis under `workflow:{ticket_id}`.

**Step 2 — Classify.** A classifier agent reads the ticket and assigns a priority: P1 (outage), P2 (bug), or P3 (question). I set temperature to 0.2 and limit output to 10 tokens. If the classifier returns anything outside P1–P3, the workflow defaults to P3 and logs a warning.

**Step 3 — Retrieve.** A research agent queries Pinecone for the five most relevant knowledge-base articles. It filters results to chunks scored above 0.75. If fewer than two chunks pass, the agent marks the ticket as “low confidence” and skips drafting.

**Step 4 — Draft.** A drafting agent writes a response under 400 tokens, using only the retrieved chunks as source material. Temperature is 0.7. It must cite at least one article ID in the output.

**Step 5 — Review.** A review agent scans the draft for PII (email addresses, phone numbers, internal server names). If PII is found, it loops back to Step 4 with a “remove PII” instruction. The loop runs a maximum of three times. On the fourth failure, the ticket is flagged for manual review.

**Step 6 — Approve or send.** P1 tickets require a human approval click in Slack. P2

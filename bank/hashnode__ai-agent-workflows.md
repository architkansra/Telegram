# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Pattern

The first time I chained three LLM calls together, the second agent hallucinated a URL and the third agent tried to scrape it. That taught me the difference between a chatbot and a workflow: a chatbot answers; a workflow executes a sequence with checks in between.

I define an AI agent workflow as a directed graph where each node is an LLM call with a specific role, and edges are deterministic rules that decide what happens next. Over the last few builds, I have settled on a four-node pattern that works across support ticket triage, content research, and lead qualification.

## The pattern I use

1. **Classifier** – Reads the raw input and assigns it a route.  
   Example: "billing," "technical," or "sales." If confidence is below 0.8, it routes to a human queue instead of an agent.

2. **Worker** – Performs the core task using retrieved context.  
   For a billing ticket, this node pulls the last three invoices from a database and drafts a summary. I limit it to one tool call per run to prevent runaway loops.

3. **Validator** – Checks the worker’s output against a hard constraint.  
   It does not use an LLM for this. I write a small Python function that verifies the response contains a ticket ID, a dollar amount, or whatever schema the next step expects. If validation fails, the workflow loops back to the worker with the error message appended to the prompt.

4. **Router** – Decides the final destination: send to the user, save to CRM, or escalate.

This loop keeps hallucinations from reaching the customer because every generative step is followed by a deterministic gate.

## A concrete example

I built a workflow that processes inbound support emails. Here is the actual flow:

- **Input:** Raw email text and sender address.
- **Node 1:** Classifier reads the subject line and body. Output: `{"route": "technical", "confidence": 0.92}`.
- **Node 2:** Worker queries a vector index of past resolved tickets and writes a draft reply.
- **Node 3:** Validator runs a regex check for a ticket number and a refund policy reference. If either is missing, it returns the draft to Node 2 with the instruction: "Add a ticket number and cite section 4.2 of the refund policy."
- **Node 4:** If validation passes, the draft is saved to the help desk as an internal note. If it fails after three attempts, the email is flagged for manual review.

In practice, this workflow handles about 70 percent of incoming messages without human intervention. The remaining 30 percent either fail validation three times or fall below the classifier confidence threshold.

## Tools and stack

- **Orchestration:** LangGraph or CrewAI, depending on whether I need strict control over state transitions (LangGraph) or a more role-based crew setup (CrewAI).
- **LLM provider:** OpenAI API or Anthropic API. I keep the provider behind an interface so I can swap models without rewriting the graph.
- **State storage:** PostgreSQL with Supabase for conversation history and retry logs.
- **Scheduling/triggering:** n8n or a simple cron job that polls an inbox and pushes new messages into the workflow entry point.
- **Validation:** Plain Python functions. I do not trust an LLM to validate its own output.

A single run of the support workflow costs roughly $0.15 to $0.30 in tokens, depending on how much context the worker retrieves. End-to-end latency is usually under 15 seconds, including database lookups and validation retries.

## One honest limitation

The biggest trade-off is

# AI agent workflows

# Building Reliable AI Agent Workflows: My Step-by-Step Approach

I stopped treating LLMs as chatbots and started treating them as workers on an assembly line. The first agent I built had access to a customer database and a refund API. It processed a return correctly once, then issued a full refund for a damaged item because the customer used the word "broken" in a subject line. That taught me the difference between a prompt and a workflow.

An agent workflow is not a single model call. It is a sequence of discrete steps where one agent's output becomes another agent's input, with guardrails, retries, and sometimes a human in the middle. Here is how I build them, the stack I use, and where they break down.

## The anatomy I follow

Every agent workflow I ship follows the same loop:

1. **Trigger** – An event starts the process: a webhook, a scheduled job, or a message in a queue.
2. **Classifier** – A small model routes the input to the correct path. It does not solve the problem; it only decides which specialist handles it.
3. **Specialist agents** – Each agent has one job: extract entities, search a knowledge base, draft a response, or call an external API.
4. **Reviewer** – A separate agent checks the output for policy violations, hallucinations, or missing data before anything is sent to a user.
5. **Sink** – The final result is delivered: an email, a database row, a Slack message, or a task assigned to a person.

If any step fails, the workflow retries up to three times with exponential backoff. On the fourth failure, it escalates to a human queue.

## My actual stack

I use Python as the orchestration layer. For agent coordination I use LangGraph because it lets me define cycles and conditional edges explicitly rather than hoping a model figures out the order on its own.

- **LLM provider:** OpenAI API (GPT-4o for complex reasoning, GPT-4o-mini for classification)
- **Vector memory:** Pinecone, with 1536-dimensional embeddings from `text-embedding-3-small`
- **Task queue:** Redis with RQ for retries and visibility
- **Notifications:** Slack incoming webhooks and SendGrid for email
- **Observability:** LangSmith for tracing each agent's input, output, and token usage

Typical parameters I set:
- Temperature: `0.2` for extraction and review agents, `0.7` for drafting agents
- Max tokens: `4000` for drafting, `500` for classification
- Retry limit: `3`
- Timeout per agent call: `30` seconds

## A concrete workflow: support ticket triage

This is the workflow I run in production for a SaaS product. It handles inbound support emails.

**Step 1: Ingest.**  
An inbound email hits a webhook. The parser strips signatures and quoted replies, leaving only the customer's message. I store the raw text and metadata in PostgreSQL.

**Step 2: Classify.**  
A `GPT-4o-mini` agent reads the message and returns JSON with `category` (billing, technical, feature-request, spam), `priority` (low, medium, high), and `sentiment` (positive, neutral, angry). If confidence is below 0.8, it goes straight to a human.

**Step 3: Retrieve.**  
A retrieval agent searches Pinecone for the three most relevant help-document chunks based on the ticket text. It appends those chunks to the context window for the next agent.

**Step 4: Draft.**  
A drafting agent writes a response using the retrieved documents as source material. It

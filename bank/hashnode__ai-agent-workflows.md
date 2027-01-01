# AI agent workflows

# Building Reliable AI Agent Workflows

I stopped treating LLMs as chat boxes and started treating them as workers inside a workflow. That shift is what made my agents move from demo-quality to production-quality.

An agent workflow is a directed graph where an LLM decides which tool to call next, based on the output of the previous step. Instead of one giant prompt, you chain small, specialized calls together. Below is the pattern I use, the tools I reach for, and the trade-off I accept.

## The pattern I use

I build three types of flows:

- **Sequential**: Step A feeds Step B feeds Step C. Good for extraction, enrichment, and formatting.
- **Parallel**: One input fans out to three independent agents, then a reducer merges the results. Good for comparing vendor quotes or checking a claim against three knowledge bases.
- **Supervisor**: One LLM acts as a router. It reads the state, picks a worker, reads the result, and either picks another worker or finishes.

For a support ticket triage system I maintain, the supervisor flow looks like this:

1. Classify intent (billing, technical, account).
2. If billing, call the Stripe lookup tool. If technical, query the internal vector store.
3. Draft a response.
4. Pass the draft to a critic agent that checks it against the source documents.
5. If the critic flags a hallucination, rewrite once. If it fails twice, mark the ticket for human review.

## Tools in my stack

- **Orchestration**: LangGraph or CrewAI, depending on how much control I need over state transitions.
- **Models**: GPT-4o-mini for routing and classification; Claude 3 Sonnet for drafting and criticism.
- **Vector store**: Chroma, with 1536-dimensional embeddings from `text-embedding-3-small`.
- **State**: Redis with a 24-hour TTL per conversation thread.
- **Triggers**: n8n for webhook intake and Slack notifications.

## Step-by-step: how I build one

**1. Define the state schema**  
I use Pydantic to model what moves between nodes. For the ticket router, the state includes `ticket_id`, `intent`, `customer_context`, `draft_response`, `critic_score`, and `retry_count`. Typed state prevents the graph from passing `None` into a tool that expects a string.

**2. Write tools with strict JSON schemas**  
Every tool gets a narrow, explicit schema. A Stripe lookup tool accepts only `customer_email` and returns only `invoice_status` and `amount_due`. Broad schemas invite the model to hallucinate parameters.

**3. Set hard timeouts**  
Each LLM call gets a 30-second timeout. If the model hangs, the workflow catches the exception, increments `retry_count`, and either retries or escalates.

**4. Retry with exponential backoff**  
I retry failed tool calls at 1s, 2s, and 4s. After the third failure, the node marks the item as `needs_human` and stops. This prevents infinite loops when an API is down.

**5. Add a human-in-the-loop gate**  
Any action that writes to a database, sends an email, or issues a refund requires approval. The workflow pauses, writes to a review queue, and waits for a human to click confirm.

**6. Log tokens and latency per node**  
I log input tokens, output tokens, and wall-clock time for every LLM call. If one node starts costing more than the rest combined, I know where to optimize the prompt or swap to a cheaper model.

## One honest limitation

Non-determinism. The same ticket can route through the graph

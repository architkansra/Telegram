# AI agent workflows

# Building Deterministic AI Agent Workflows That Actually Run

The first agent I built looped for forty minutes and cost twelve dollars before I killed the process. It had no stop condition, no budget check, and no way to tell when it was stuck. Since then, I have rebuilt my agent workflows as finite state machines with hard limits, and they run unattended for weeks.

An AI agent workflow is not a single prompt. It is a graph of nodes where a model decides which tool to call, observes the result, and decides again—until a goal is met or a limit is hit. The difference between a demo and a production workflow is guardrails.

## The stack I use

I write these workflows in Python using LangGraph for state management, with PostgreSQL for checkpoints and Redis for short-term memory. For model access, I route through a lightweight proxy so I can swap providers without rewriting nodes. My default tools are:

- A web search tool with a ten-second timeout
- A SQL read-only tool against a reporting database
- A PDF parser that extracts text into chunks of 1,000 characters
- A Slack notification tool with rate limiting

I set the model temperature to 0.1 for routing decisions and 0.4 for generative steps. Every LLM call has a maximum of three retries with exponential backoff, and the entire agent is capped at eight tool-calling iterations.

## A concrete workflow: support ticket triage

Here is the exact flow I run for inbound support tickets.

**State schema**  
Each node reads and writes the same state object:
- `ticket_id`: string
- `raw_text`: string
- `category`: string or null
- `confidence`: float or null
- `suggested_reply`: string or null
- `escalate`: boolean
- `attempts`: integer

**Node 1: Classifier**  
The model reads `raw_text` and outputs a category and confidence score. I use a few-shot prompt with ten examples from historical tickets. If confidence is below 0.75, the router sends the ticket to Node 2. Otherwise, it skips to Node 4.

**Node 2: Retrieval**  
The agent queries the internal knowledge base using semantic search. It pulls the three most relevant articles and appends them to the state as context. This step always runs; it is not optional.

**Node 3: Re-classifier**  
With the retrieved articles in context, the model attempts classification again. Confidence usually rises. If it still stays below 0.75 after this pass, `escalate` is set to true.

**Node 4: Draft generator**  
If not escalated, the model drafts a reply using the ticket text and the winning category's template. The draft is saved to a database table, not sent automatically.

**Node 5: Auditor**  
A second model call checks the draft for hallucinated policy claims. If it finds any, it flags the draft for human review and sets `escalate` to true.

**Termination**  
The graph ends after Node 4 or Node 5. There is no loop back to Node 1. A cron job picks up drafts marked ready and sends them during business hours.

## How I debug these workflows

LangGraph checkpoints save the full state after every node. When a ticket misroutes, I replay the checkpoint and inspect exactly what the model saw and what it returned. I also log token counts per node. If one node consistently uses 40 percent of the total tokens, I rewrite its prompt to be more constrained.

## The honest limitation

The biggest trade-off is cost variability. Because the model chooses the path, the same input can take three tool calls one time and seven

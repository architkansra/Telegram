# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I used to write linear scripts: fetch data, transform it, send an email. If a step failed, the whole thing broke and I got an alert at an inconvenient hour. I moved to agent workflows because I needed a system that could decide what to do next based on what it found, not just follow a fixed list of commands.

An AI agent workflow is a directed graph. Nodes are steps—LLM calls, tool executions, database writes—and edges are conditional routes decided by the model or by rules. Instead of hardcoding `if lead.score > 70`, I let an agent evaluate context and choose the next node.

Here is the stack I use and how I put it together.

## The stack

- **Orchestration:** LangGraph (Python). It handles state, checkpoints, and cyclic edges so an agent can revisit a step if needed.
- **Model:** A tool-calling LLM accessed via API. I keep temperature at 0.2 for execution steps and 0.7 for planning or synthesis steps.
- **State store:** Postgres with LangGraph checkpointers. Every run saves state after each node, so I can resume from the exact point of failure.
- **Trigger:** n8n webhooks. An external event—form submission, inbound email, database row—kicks off the graph.
- **Validation:** Pydantic models for every agent output. If the model returns malformed JSON, the node retries up to three times before escalating.

## A concrete workflow: lead enrichment and routing

This is a workflow I run in production. It takes an inbound lead and decides whether to create a CRM opportunity, draft a nurture email, or flag a human for review.

**Node 1: Intake parser**
Receives the webhook payload. Extracts email, company domain, and any free-text notes. Outputs a structured `LeadInput` object.

**Node 2: Research agent**
Receives the domain. Uses a search tool and a scraper to find company size, industry, and recent funding. Returns a summary under 500 tokens. I cap this step at 30 seconds; if it hangs, the graph falls back to domain-only data.

**Node 3: Qualification agent**
Takes the research summary and scores the lead from 0 to 100 against my ideal customer profile. It must output a JSON object with `score`, `reason`, and `recommended_action`.

**Node 4: Router**
Reads the score:
- 80 or higher: create CRM record, assign to sales, send Slack notification.
- 40 to 79: draft a personalized email, save to drafts folder, notify marketing.
- Below 40: log and close.

**Node 5: Human-in-the-loop gate**
If the qualification score falls between 45 and 55, the graph pauses and posts a Slack message with approve/reject buttons. The run waits up to 24 hours for a response before defaulting to the nurture path.

**Loop guard**
I set a maximum of 10 iterations per run. If an agent keeps routing back to itself without reaching a terminal node, the graph halts and alerts me. Without this, a misconfigured prompt can loop indefinitely and burn through tokens.

## Error handling and observability

Every node wraps its LLM call in a try/except block. On failure, LangGraph rewinds to the last checkpoint and replays the node. I log token counts per node so I can spot which step is driving cost. I also trace the full state history for every run, which makes it possible to replay a failed execution with the exact same inputs.

## The honest trade-off

Agent workflows are

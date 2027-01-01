# AI agent workflows

# Building Reliable AI Agent Workflows: My Step-by-Step Framework

I used to treat large language models like a fancy search bar. I’d type a prompt, get an answer, and copy-paste it somewhere else. The moment I tried to chain three or four of those answers together, the system fell apart. Context got lost, steps were skipped, and I spent more time fixing the pipeline than doing the actual work.

That changed when I stopped thinking about prompts and started thinking about workflows.

## What an AI agent workflow actually is

An AI agent workflow is a directed graph. You have nodes—an LLM call, a tool execution, a database write, a human approval—and edges that decide what happens next based on the output of the previous node. The LLM is not the whole system. It is one component inside a loop that can read, act, observe, and decide whether to continue or stop.

I run mine with three non-negotiable rules:

1. Every agent loop has a hard iteration cap. I set mine at 10. Without this, a misconfigured tool can burn through an API budget in minutes.
2. Every tool call has a timeout. I use 3 seconds for lightweight APIs and 15 seconds for browser-based scrapers. Anything longer gets killed and retried once.
3. Every state change is logged. I write inputs, outputs, and token counts to a table so I can trace exactly where a run went wrong.

## The stack I use

I have settled on a small, repeatable stack:

- **Orchestration:** LangChain with LangGraph for stateful graph execution
- **Vector memory:** Pinecone, with 512-token chunks and 50-token overlap
- **Glue and triggers:** n8n for webhooks and scheduled jobs
- **Models:** OpenAI API for structured extraction, Anthropic API for long-form synthesis
- **Search:** Serper API for web lookups
- **Storage:** PostgreSQL for structured records, Google Sheets for human-readable logs

Temperature settings matter more than people admit. I use `0.2` for extraction and classification tasks where I need deterministic JSON. I use `0.7` for drafting emails or summarizing research where some creativity is useful.

## A concrete example: lead enrichment

Here is a workflow I run weekly. It takes a list of company domains and returns enriched profiles with a personalized opening line for outreach.

**Step 1: Trigger.** A new row lands in a Google Sheet. n8n catches the webhook and passes the domain to the orchestrator.

**Step 2: Search.** The agent queries a search API for the domain plus “about us” and “pricing.” It saves the top three URLs.

**Step 3: Scrape.** A headless browser pulls the text from those pages. The text gets chunked and embedded into Pinecone.

**Step 4: Extract.** An LLM queries the vector store and returns structured fields: industry, estimated employee count, tech stack, and recent funding stage. I force JSON output so the next step can parse it reliably.

**Step 5: Draft.** A second LLM call writes a two-sentence opening line based on the extracted fields. It references one specific detail from the company’s site so it does not read like a template.

**Step 6: Write back.** n8n updates the original Google Sheet row and creates a draft in Gmail.

The full run takes about 90 seconds per domain and costs roughly $0.08 in API tokens and search calls.

## How I build a new workflow

1. **Map the graph on paper.** I draw boxes for each action and arrows for each decision point. If I cannot draw it, I cannot code it.
2. **Write the tools first.** I build each tool as a

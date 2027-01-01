# AI agent workflows

# Building Reliable AI Agent Workflows Without the Hype

I started building AI agent workflows because I was tired of copying outputs between chat windows and spreadsheets. A single research task used to mean ten manual steps: open a browser, find a competitor page, copy pricing, paste into a sheet, repeat. I wanted a system that could plan its own steps, call the tools it needed, and stop when the job was done.

Here is how I build them, what stack I use, and where they still break.

## What I mean by an agent workflow

An agent workflow is not just a prompt sent to a model. It is a loop where a language model decides which tool to call, reads the result, and decides what to do next. The loop ends when a condition is met—usually a structured output, a human approval, or a hard step limit.

I treat the model as the controller, not the worker. The worker is the code: scrapers, APIs, database writes, and validation functions.

## The stack I actually use

- **Language model access:** OpenAI API and Anthropic API, depending on the task. I use GPT-4-class models for planning and smaller models for extraction.
- **Orchestration:** LangGraph for stateful graphs. It lets me define nodes and edges explicitly instead of hoping the model figures out the order.
- **Search:** Serper API for web search results returned as JSON.
- **Storage:** Supabase for saving intermediate state and final outputs.
- **Human gate:** A simple Notion database or Airtable base where I review outputs before they go live.

Typical settings I start with:
- Temperature `0.1` for extraction and validation steps.
- Temperature `0.7` for drafting and summarization.
- Maximum `5` iterations per agent run to prevent infinite loops.
- `30` second timeout per tool call.

## A concrete workflow: competitor pricing monitor

This is a workflow I run on a schedule. It takes a list of competitor domains and returns a clean pricing table.

**Step 1: URL discovery**
The agent receives a domain. It calls a search tool with the query `"[domain] pricing"`. It parses the top three results and picks the most likely pricing page URL.

**Step 2: Extraction**
A scraper node fetches the page HTML. A second model call extracts pricing tiers, features, and limits into a fixed JSON schema:
```json
{
  "tier": "string",
  "price_monthly": "number",
  "features": ["string"],
  "limit": "string or null"
}
```

**Step 3: Validation**
A validation node checks that `price_monthly` is a number and that at least one feature exists. If validation fails, the agent retries the extraction once with a corrected prompt. If it fails again, the node flags the domain for manual review.

**Step 4: Storage**
Valid records are inserted into Supabase. Invalid records are logged with the raw HTML so I can debug later.

**Step 5: Human gate**
A row is added to a Notion table with status `pending_review`. I look at it once a week and flip it to `approved`. Only approved rows are exposed to the rest of the business.

## How I structure the code

I separate the workflow into three layers so I can test them independently.

**Tool layer:** Pure functions with no LLM involvement. `search_web(query)`, `fetch_page(url)`, `extract_json(text, schema)`, `write_to_db(record)`. Each function returns a success or error object.

**Agent layer:** LangGraph nodes that call the model with a system prompt describing available tools. The model outputs a tool choice and arguments. The graph executes the tool, feeds the result back, and repeats.

**Control layer:** Step counters, timeouts, and circuit

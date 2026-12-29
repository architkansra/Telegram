# AI agent workflows

# How I Actually Run AI Agent Workflows Without Them Running Away

I've been building agent-based workflows for about eighteen months now, mostly for client automation: lead enrichment, support ticket triage, and content research pipelines. Most of what's published on "AI agents" is either hype or a five-minute LangChain demo. Here's what actually survives contact with real workloads.

## What I Mean by an Agent

Not a chatbot. An agent is a loop: it takes a goal, picks a tool, executes, reads the result, and decides the next step. The distinction matters because a chatbot answers questions; an agent changes state in the world. My first production agent was a simple one: take a company name, look it up in Crunchbase, pull the founding date and funding, then write a one-paragraph summary into a Notion page. That's it. No reasoning theater. Three tools, a clear output, a stop condition.

## The Architecture I Actually Use

I stopped using monolithic agent frameworks around month four. Too much magic, too little control over retries and costs. Now I run a dumb orchestrator with smart prompts.

The stack:

- **Trigger**: a cron job or webhook (n8n handles this fine, or a simple Cloudflare Worker).
- **Queue**: Redis. Every task gets a job ID. The agent pulls, processes, marks done or failed.
- **Executor**: a Python script that calls the LLM with a system prompt defining the available tools as JSON schemas. I use Claude or GPT-4o depending on the task; tool-calling reliability beats raw reasoning for structured work.
- **Tools**: thin HTTP wrappers. Each tool does one thing. Search, scrape, write to Notion, send email. No tool chains inside a tool.
- **State**: Postgres. Every step writes a row: job_id, step, tool, input, output, tokens, cost, timestamp. This is the single most important decision I made. When an agent fails, I can replay from any step.

## The Patterns That Earned Their Keep

**Cap the loop.** Every agent gets a hard maximum of 12 tool calls. If it hasn't finished, it stops and writes a "stuck" status. Without this, I watched one agent spend $14 in an hour retrying a broken scraper in a loop. Twelve is arbitrary but practical for my workloads.

**Separate planning from execution.** For complex tasks I run a two-phase agent: first, a planning call that outputs a JSON list of steps and tools. Then a second loop executes them. The planner can be wrong, but it's wrong in a way I can read and correct. Single-loop agents hide their reasoning inside tool choices.

**Tool outputs get truncated.** Web pages are huge. I cap scraped text at 4,000 tokens before feeding it back to the model. Anything important is usually in the first chunk anyway, and this cut my context costs by roughly 60%.

**Retries are explicit, not automatic.** A failed tool call returns an error object to the model with a `retryable: true/false` flag. The model decides whether to retry. This sounds fragile but it's actually more honest than blind retries, because the model can choose a different approach.

## A Concrete Example

Client: an e-commerce brand wanting daily competitive price monitoring. The agent:

1. Receives a list of 40 competitor product URLs from a Google Sheet.
2. For each URL, scrapes the product page, extracts price and stock status.
3. Compares against their own price from Shopify API.
4. Writes a row to a Google Sheet: competitor, their price, our price, delta, alert flag.
5. If delta exceeds 15%, sends a Slack message.

That's 40 iterations of a 5-step agent. Runs in about 3 minutes. Costs around $0.40 per run in LLM calls. Before this, a VA spent four hours a day on it.

## The Honest Limitation

Agents fail silently in ways that are hard to notice. A tool returns a 200 with an empty body and the agent happily writes "price not found" to the sheet. I've lost real money to this. My mitigation is a daily audit job: it re-checks 10% of the previous day's writes by re-scraping and comparing. It's not elegant, it's not automatic recovery, it's just a human-in-the-loop check that catches drift. If you're building agents for anything with financial consequences, build the audit before you build the agent.

## Cost Reality

Rough numbers from my last month of runs across all clients:

- Total LLM spend: $312
- Tasks completed: ~1,800 agent runs
- Failures requiring manual intervention: 47 (about 2.6%)

Most of the 47 were tool failures, not reasoning failures. The model is rarely the problem. The scrapers, the APIs, the rate limits are the problem. Budget your time accordingly.

## Where to Start

Don't build a general agent. Pick one repetitive task with a clear input, a clear output, and a tolerance for occasional errors. Build the logging first. Then the tools. Then the loop. Add the planner only when the single loop starts failing in ways you can't debug.

The boring advice is the right advice here.

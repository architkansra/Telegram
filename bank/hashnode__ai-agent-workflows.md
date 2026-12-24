# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I stopped treating AI agents like chatbots and started treating them like cron jobs. A chatbot waits for input; an agent workflow needs to start, act, fail, retry, and finish without me watching the screen. After building a few of these, I settled on a repeatable structure that keeps runs bounded, observable, and cheap.

## The loop I use

Every agent I deploy follows the same four-step cycle:

1. **Plan** – The model decides what to do next based on the current state.
2. **Act** – It calls one tool from a fixed registry.
3. **Observe** – The tool result gets appended to the state.
4. **Reflect** – It decides whether the goal is met or if another step is needed.

I cap this loop at five steps per run. Without a hard ceiling, an agent can spiral into recursive tool calls and burn through tokens before you notice.

## Tools in my stack

I write these in Python because the ecosystem is the most mature. My standard stack looks like this:

- **Language model**: OpenAI API via the `openai` Python SDK
- **Schema validation**: Pydantic models for every tool input and output
- **State store**: SQLite file on disk, one row per agent run
- **Retries**: `tenacity` with exponential backoff, max three attempts
- **Timeout**: 30 seconds per LLM call

I keep the model temperature low—usually 0.1—for extraction and routing steps, and bump it to 0.7 only when the agent needs to generate creative copy or summarize unstructured text.

## A concrete example

The first agent I put on a schedule was a lead-enrichment workflow. Given a company domain, it had to return company size, tech stack, and a likely contact email.

The tool registry contained exactly three functions:

- `dns_lookup(domain)` – returns MX and TXT records
- `scrape_homepage(url)` – returns the first 4,000 characters of visible text
- `extract_entities(text, schema)` – returns structured JSON matching a Pydantic model

A typical run cost about $0.12 and finished in under 90 seconds. If the scraper returned a 404 or the LLM produced invalid JSON, the retry handler caught it, logged the failure to SQLite, and tried once with a simpler prompt. After three failures, the run marked itself `failed` and queued a Slack notification.

## State management

I write the full conversation history and tool outputs to SQLite after every single step. If the process crashes mid-run, I can restart from the last committed state instead of replaying from scratch. I also store a hash of the input parameters so identical jobs don't run twice within a 24-hour window.

## The honest limitation

Agents are non-deterministic. Give the same input to the same workflow twice, and it may choose a different tool order or produce a slightly different summary. I never let an agent write directly to a production database or send outbound email without a human approval step. The trade-off is speed versus safety: fully autonomous agents move faster, but audited agents sleep better at night.

## What I check before deploying

Before I put any agent workflow on a schedule, I verify four things:

1. Every tool has a strict Pydantic schema, not a free-text description.
2. There is a maximum step count enforced in code, not just in the prompt.
3. Failed runs leave enough logs in SQLite to debug without re-running the agent.
4. Destructive actions require a separate confirmation table or API endpoint.

If you start with those guardrails, the agent becomes a background worker rather than a experiment you have to babysit.

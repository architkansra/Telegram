# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

The first time I turned an AI agent loose on a lead list, it burned $14 in API calls and never sent a single email. It kept retrying the same broken scraper, hallucinating phone numbers, and looping between two steps until I killed the process. That run taught me the difference between a clever prompt and a workflow that can operate unattended.

I now treat an AI agent workflow as a state machine where the LLM is just one component among several. The model handles reasoning and formatting, but the orchestration handles retries, timeouts, memory, and handoffs. Here is the pattern I use, the tools I wire together, and the one trade-off I accept every time.

## The skeleton I reuse

Every agent workflow I build follows the same six-block shape:

1. **Trigger** – A webhook, schedule, or new row in a database starts the run.
2. **Planner** – An LLM receives the goal and outputs a JSON task list, not free text.
3. **Executor** – A deterministic layer runs tools: web fetch, database query, calculator, or email send.
4. **Critic** – A second LLM call checks the executor output against a hard rubric before it moves forward.
5. **Memory** – The result is embedded and stored in a vector database so future runs can reference it.
6. **Delivery** – The final artifact goes to Slack, email, or a spreadsheet, with a human-approval gate if the confidence score is below a threshold.

This shape keeps the LLM from having unsupervised access to side effects. If the planner hallucinates a step, the executor rejects it. If the executor returns garbage, the critic catches it and routes the run to a dead-letter queue instead of publishing bad data.

## A concrete example: vendor research agent

I run a workflow that takes a company domain and returns a one-page brief: pricing model, tech stack signals, and a fit score against my ideal customer profile.

**Input:** `stripe.com`

**What the planner outputs:**
```json
{
  "tasks": [
    {"tool": "web_fetch", "url": "https://stripe.com/pricing", "selector": ".pricing-card"},
    {"tool": "web_fetch", "url": "https://stripe.com", "selector": "meta[property='og:description']"},
    {"tool": "calculate_fit", "criteria": ["B2B SaaS", "developer tools", "pricing public"]}
  ]
}
```

**Executor:** A headless browser fetches the pages, extracts text with CSS selectors, and passes chunks to an embedding model. Total runtime averages 90 seconds.

**Critic:** A separate model call compares the extracted pricing text to a rubric. If it cannot find a monthly price or an enterprise contact path, it flags the run as `needs_review` and posts to a Slack channel instead of writing to the CRM.

**Numbers I track:**
- Average cost per run: $0.08 in API and scraping fees
- Success rate without human intervention: about 82%
- Failure causes: selector changes on target sites (60% of failures), rate limits from search APIs (30%), and LLM reasoning errors (10%)

## My current stack

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | n8n | Visual workflow editor with built-in retry and timeout logic |
| LLM access | OpenAI API + Anthropic API | I switch models by task; cheaper model for planning, stronger model for criticism |
| Vector memory | Pinecone | Stores run summaries so similar domains don't get re-researched |
| Tool execution |

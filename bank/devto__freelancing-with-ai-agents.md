# Freelancing with AI agents

# How I Freelance with AI Agents

I billed $4,200 for a project that took eleven hours. The client paid because I did not sell them a chatbot. I sold them a worker that logs in, scrapes competitor pricing, summarizes changes, and drops a brief into their Slack channel every morning. That is the difference between freelancing with AI assistants and freelancing with AI agents: assistants wait for prompts. Agents execute loops.

Here is how I structure the work, what I charge, and where it breaks.

## What I mean by an agent

To me, an agent is a script with three parts:

1. **Trigger**: A schedule, a webhook, or a new row in a database.
2. **Reasoning layer**: An LLM that decides what to do next based on tool outputs.
3. **Action layer**: Code that clicks, reads, writes, or sends data to an API.

A chatbot answers questions. An agent updates a CRM, files an invoice, or monitors a vendor portal and flags anomalies.

## My stack

I keep the stack boring so clients can hand it off.

- **Language**: Python
- **Agent framework**: CrewAI or LangChain, depending on whether the workflow is sequential or needs more autonomy
- **LLM provider**: OpenAI API or Anthropic API, chosen by task cost and context length
- **Browser automation**: Browserbase or Playwright for sites without public APIs
- **Search**: Serper.dev
- **Notifications**: Slack webhooks or email via SendGrid
- **Scheduling and glue**: n8n or cron jobs on a small VPS
- **Invoicing**: Stripe, with a 50% deposit upfront

## A real project example

A client ran a resale business and spent roughly ten hours a week checking five competitor websites for price changes on their top 200 SKUs. They copied prices into a Google Sheet, highlighted deltas, and messaged their pricing manager.

I built an agent that:

1. Runs every morning at 6:00 via a cron job.
2. Uses Playwright to log into each competitor portal (handling cookie banners and two-factor authentication where possible).
3. Extracts current prices and stock status for the 200 SKUs.
4. Sends the raw data to an LLM that compares it against the previous snapshot and flags anything moved more than 5 percent.
5. Posts a formatted summary to a private Slack channel.
6. Logs the full history to a PostgreSQL database.

Build time: two weeks, mostly spent fighting anti-bot measures and fixing broken selectors.

Pricing: $3,500 build fee plus $400 per month for monitoring, error handling, and minor selector updates. My effective rate on the build was roughly $175 per hour. The client’s labor cost dropped from ten hours weekly to about thirty minutes of review.

## My client onboarding process

1. **Task audit**: I ask the client to record a Loom video of the manual task. I watch for copy-paste steps, login screens, and decision points.
2. **Feasibility check**: I rule out tasks that require human judgment on subjective quality, tasks behind aggressive CAPTCHA walls, or tasks that violate terms of service.
3. **Scope lock**: We agree on trigger frequency, data sources, output destination, and what constitutes a failure requiring my intervention.
4. **Sandbox build**: I build the agent against dummy data or a staging environment first.
5. **Human-in-the-loop gate**: For any action that writes data (creating invoices, sending emails, updating records), I add an approval step so the agent drafts but does not execute without a human click.
6. **Deploy and document**: I write a one-page run

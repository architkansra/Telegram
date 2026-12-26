# Freelancing with AI agents

# How I Freelance with AI Agents

My first agent-based freelance project paid $900 for two weeks of setup. The client paid for the output, not my hours, and the agent still runs every Monday morning without me touching it.

I do not sell prompts. I sell small autonomous workflows that take a repetitive client task off their plate: lead research, content first drafts, support ticket triage, or invoice matching. Here is how I structure the work, the tools I actually use, and where it breaks down.

## What I mean by an agent

To me, an agent is a language model connected to tools and given a goal. It is not a chatbot. It does not wait for me to type a message. It receives an input, decides which tool to call, acts on the result, and repeats until the task is done or it hits a stop condition.

For freelance work, that means I can build something once, hand the client a simple interface (a form, a Slack command, or a spreadsheet), and charge for the system rather than the time I spend clicking buttons.

## The stack I use

I keep the stack boring so I do not spend my billable time debugging infrastructure.

- **Orchestration:** CrewAI or LangGraph, depending on whether I need a fixed sequence or a more flexible loop.
- **Language model:** A frontier model accessed via API. I do not hardcode a specific version because clients upgrade their own accounts, but I default to a capable reasoning model for planning and a faster, cheaper model for extraction.
- **Search and browsing:** Serper.dev for Google search results, Browserbase for headless browsing when I need to fill forms or scrape JavaScript-heavy sites.
- **Storage and state:** Supabase. I save every agent run so I can audit what happened if a client disputes an output.
- **Delivery:** n8n or Make to move data between the agent and the client’s existing tools (Google Sheets, Airtable, HubSpot, Gmail).
- **Authentication:** OAuth or API keys managed through the client’s own accounts where possible. I do not want to own their credentials.

## A real project: B2B lead enrichment

A consulting client needed a list of 500 potential prospects enriched with company size, recent funding news, and a personalized first-line for outreach. Doing this manually would have taken them roughly 40 hours.

I built an agent that did the following:

1. Accepted a CSV of company domains.
2. Searched each domain for a funding announcement or press release from the last 18 months.
3. Scraped the company’s About page to estimate employee count.
4. Wrote a one-sentence icebreaker referencing the funding or company mission.
5. Wrote the result back to a Google Sheet with a confidence score.

I set a rule: if the agent’s confidence score was below 0.7, it flagged the row for manual review instead of guessing. Out of 500 rows, about 120 needed a human second look. I reviewed those in two hours.

I billed $1,800 for the build and $300 per month for maintenance and monitoring. The client estimated they saved roughly 30 hours per month on research.

## Pricing: value, not hours

When you sell agent work, hourly billing works against you. If an agent does in ten minutes what used to take ten hours, billing by the hour punishes you for being efficient.

I use three models:

- **Build fee:** A flat project price for designing and deploying the agent. Range: $1,000 to $5,000 depending on complexity and number of integrations.
- **Retainer:** Monthly monitoring, prompt tuning, and error handling. Usually $250 to $

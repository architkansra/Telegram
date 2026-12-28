# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without a Team

I built a lead-scoring agent for a SaaS client that replaced three manual research tasks. The client had been paying an assistant to scrape LinkedIn, enrich company data, and score prospects in a spreadsheet. I replaced that workflow with connected AI agents, and now the same output arrives in their Slack channel every Monday morning without anyone touching it.

That is the shift. Freelancing with AI agents means you stop selling hours and start selling outcomes delivered by systems you configure. You are not just using a chatbot to draft emails. You are orchestrating agents that trigger, research, decide, format, and deliver work on a schedule.

Here is how I do it, and what it costs.

## Pick one repeatable client task

Agents fail when the scope is vague. I start by finding a task the client already pays for that follows the same steps every time. Good candidates:

- Weekly competitor pricing reports
- Inbound lead enrichment and scoring
- Invoice parsing and categorization
- Content brief generation from keyword lists
- Job board scraping and filtering

For my first agent project, I chose competitor monitoring. The client wanted to know when three rivals changed their pricing pages, updated features, or published case studies. Previously, a person checked those sites manually. That is a perfect agent loop: trigger on a schedule, visit pages, extract changes, summarize, and deliver.

## Map the agent loop before touching tools

I draw the workflow on paper first:

1. Trigger: timer or webhook
2. Research: browse target pages or search APIs
3. Reason: compare new content against previous versions
4. Format: write a short summary in the client’s house style
5. Deliver: post to Slack, email, or a Google Sheet

If any step requires human judgment I cannot codify, I either narrow the scope or add an approval gate where the client reviews before publication.

## My agent stack

I do not build everything from scratch. I use tools I can hand off to a client without requiring them to hire an engineer.

- **n8n** for orchestration and visual workflow logic
- **Serper.dev** for Google search results
- **Browserbase** or **Puppeteer** for page scraping when sites block simple requests
- **Anthropic Claude** via API for summarization and comparison
- **Supabase** with pgvector for storing previous page versions and detecting changes
- **Slack webhooks** for delivery

Total monthly tool cost for a typical client setup runs between $80 and $200, depending on API volume. I bill that separately or bake it into a retainer.

## Build the first agent in one day

I scope the first agent to a single source and a single output. For the competitor project:

- Source: three pricing pages
- Output: a Slack message with changed lines highlighted and a one-sentence business impact

I spend the morning wiring the scraper to n8n, the afternoon writing the prompt that tells the model what counts as a real change versus formatting noise, and the end of the day testing against last month’s cached pages. If the agent flags changes that do not matter, I tighten the prompt and rerun.

Once the logic works, I set the schedule—usually daily or weekly—and connect the client’s Slack workspace.

## Price by outcome, not hour

This is where the money changes. If I charged hourly, building the agent might take eight hours at $100 per hour, and the client would pay $800 once. Instead, I charge:

- **Setup fee:** $2,000 to $4,000 per agent, depending on source complexity
- **Maintenance retainer:** $500 to $1,000

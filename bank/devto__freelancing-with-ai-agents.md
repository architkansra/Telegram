# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What I Charge

The first client project I billed for using an AI agent was a lead qualification workflow. A consulting firm needed someone to read incoming contact-form submissions, research each company’s website, score the lead based on firmographic fit, and route high-scoring prospects to the right salesperson. Doing it manually took their operations person about ten hours a week. I built an agent that handled the research and scoring, and the human only reviewed the final routing decision.

Here is how I approach freelance work with AI agents, the stack I use, and what I charge.

## What I mean by an agent

I distinguish between an AI assistant and an AI agent. An assistant answers questions in a chat window. An agent takes actions: it can read a spreadsheet, call an API, write to a database, send an email, and loop until a condition is met. For freelance clients, that distinction is where the billable value lives.

## My current stack

I keep the stack boring and replaceable. If a client wants to take over maintenance, they should be able to hire another developer without learning a proprietary platform.

- **Orchestration:** CrewAI or LangChain, depending on how much control I need over task delegation
- **LLM:** OpenAI API (GPT-4o for reasoning, GPT-4o-mini for classification and extraction)
- **State and storage:** Supabase (PostgreSQL) for memory and job queues
- **Glue:** n8n for webhook triggers and scheduled cron jobs
- **Authentication and billing:** Stripe for invoices, OAuth for client accounts

I write most of the agent logic in Python. I avoid no-code-only agent builders because I need to debug token usage, retry logic, and API rate limits directly.

## A concrete project example

One client runs a price-monitoring service for e-commerce brands. They needed to scrape competitor product pages, detect price changes, extract the new price and SKU, and update their internal dashboard.

The agent I built does the following:

1. Reads a list of target URLs from a PostgreSQL table
2. Fetches the HTML with a headless browser
3. Uses an LLM to extract price, currency, and availability from the page
4. Compares the extracted data to the previous row in the database
5. If a change is detected, writes a new record and sends a webhook to the client’s dashboard

I spent about 14 hours building and testing it. I charged a flat project fee of $2,100, plus $250 per month for monitoring, error handling, and LLM token overages. The client’s manual data entry dropped from roughly eight hours per week to about forty minutes of exception review.

## How I price agent work

I use a three-part model:

- **Build fee:** $1,200 to $3,500, depending on the number of tools the agent needs to access and whether I need to write custom scrapers or API wrappers
- **Monthly maintenance:** $150 to $600, covering uptime monitoring, prompt tuning, and API cost overages
- **Token overage:** Billed at cost plus 20 percent if monthly API spend exceeds $50

I do not charge per hour for the agent’s runtime. I charge for the outcome and the reliability of the pipeline.

## My standard workflow for new clients

1. **Pick a repetitive task** with structured inputs and outputs. Lead research, invoice parsing, content repurposing, and support-ticket triage work well. Open-ended creative work does not.
2. **Map the manual process** step by step. I record myself doing the task once and write down every decision point.
3. **Build the manual

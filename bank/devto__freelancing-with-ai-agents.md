# Freelancing with AI agents

# Freelancing With AI Agents: A Practical Workflow

The first agent I deployed for a client cost me $11 in API credits and saved roughly 20 hours of manual data entry per month. It was not a chatbot. It was a small script that read a spreadsheet, searched public business records, drafted outreach emails, and logged responses into a CRM. I reviewed its output before anything went live, but the heavy lifting was autonomous. That project changed how I price freelance work.

Here is how I actually use AI agents in client freelancing, what I charge, and where the system breaks down.

## What I mean by "agent"

When I say agent, I mean a system that chains multiple LLM calls together with tools and memory to complete a multi-step task without me typing every prompt. It is different from asking a model to write a blog post. An agent can:

- Query a database
- Call a third-party API
- Write and save files
- Send emails or Slack messages
- Loop until a condition is met

I usually build these with LangGraph or CrewAI, connect them to OpenAI or Anthropic APIs, and store state in Supabase or Airtable. The client rarely sees the framework. They see the result.

## A real project breakdown

A marketing client needed competitor pricing data collected from ten websites every Monday, summarized, and dropped into a Google Sheet. Manually, that took a freelancer about four hours each week.

I built an agent that:

1. Visits each URL using a headless browser tool
2. Extracts pricing tables with an LLM
3. Normalizes the data into a consistent schema
4. Writes rows to Google Sheets via API
5. Sends me a Slack message if any selector breaks

Build time: two days.  
API cost: roughly $22 per month.  
Client fee: $1,600 build plus $350 per month maintenance.  
Time spent per month after launch: about 45 minutes, mostly checking error logs.

The client pays for the outcome, not my hours. That is the pricing shift agents force.

## My standard workflow

**Step 1: Pick a bounded task**  
I only automate work with clear inputs and outputs. "Do my marketing" is too vague. "Scrape invoices, match them to purchase orders, and flag discrepancies" is perfect.

**Step 2: Map the tools**  
I list every external system the agent needs to touch: email, database, CMS, payment processor, file storage. I write down the API documentation links before I write code.

**Step 3: Build in shadow mode**  
For the first two weeks, the agent drafts outputs but does not execute final actions. It writes emails to a draft folder instead of sending them. It adds rows to a staging table instead of the production database. I review every output.

**Step 4: Add human checkpoints**  
I never let an agent spend money, delete data, or send client-facing messages without an approval button. A simple Slack slash command or a checkbox in Airtable works.

**Step 5: Handoff and document**  
I record a Loom video showing how to restart the agent, where to find logs, and what to do when it gets stuck. I also leave a one-page runbook with API keys, rate limits, and rollback steps.

## Pricing with agents

Hourly billing breaks when an agent compresses ten hours of work into twenty minutes. I use three models:

- **Build fee:** One-time cost for architecture, prompts, tool integration, and testing.
- **Maintenance retainer:** Monthly fee for monitoring, prompt tuning, and fixing broken API connections.
- **Outcome fee:** A percentage of savings or revenue generated, when the client

# Freelancing with AI agents

# Freelancing with AI Agents: How I Divide Client Work Between Myself and Automation

I use AI agents to handle the repetitive parts of client projects so I can focus on the parts that require judgment. One client needed 400 competitor product pages scraped, cleaned, and formatted into a pricing spreadsheet. In the past, that would have been two days of manual copy-pasting. Now I spin up an agent, review the output, and deliver the file in an afternoon.

Here is how I split the work, what tools I use, and where I draw the line.

## What I mean by "agent"

I do not mean a chatbot that answers questions. I mean software that can take a goal, break it into steps, use tools, and produce a file or send a message without me clicking every button. The agent plans the steps; I provide the goal, the credentials, and the final review.

## My stack

I keep the toolbox small so I am not spending more time managing automation than doing billable work.

- **Cursor** with GitHub Copilot for writing and refactoring code
- **n8n** for self-hosted workflow automation (scraping, API calls, email triggers)
- **Perplexity** for research that requires citations
- **Puppeteer** for browser automation when a site has no API
- **OpenAI API** (GPT-4 class models) for reasoning inside agent loops

I cap my monthly agent API spend at $300 and bill clients a flat automation fee on top of my project rate. That way the client pays for the result, not for my token usage.

## The workflow I use on every project

### Step 1: Decide what is agent work and what is human work

Before I write a single line of automation, I list every task in the project and mark it:

- **Agent**: data collection, formatting, first drafts, summarizing long documents, generating test data
- **Human**: client interviews, final quality checks, architectural decisions, anything that touches production code or legal documents

If a task requires empathy, negotiation, or a signature, I do it myself. If it requires moving information from point A to point B, I consider an agent.

### Step 2: Build the agent with a narrow scope

I never tell an agent to "do my freelancing." I give it one job. For the competitor pricing project, the agent did this:

1. Read a list of URLs from a Google Sheet.
2. Visit each URL and extract product name, price, and availability.
3. Save each record to a CSV.
4. Flag any page where the price selector failed so I could fix it manually.

The whole script was under 120 lines. It took me two hours to write and test. It saved roughly twelve hours of manual work across the engagement.

### Step 3: Review before delivery

I never send agent output straight to a client. I open the CSV, spot-check ten random rows, and compare them against the live sites. If the error rate is above 5 percent, I rewrite the selector and run it again.

This review step is non-negotiable. Agents hallucinate prices, misread tables, and break when a website changes its HTML structure. My name is on the deliverable, not the agent's.

### Step 4: Price for value, not hours

Because agents compress time, hourly billing works against me. If a task used to take twenty hours and now takes two, charging by the hour penalizes efficiency.

I switched to flat project fees with an explicit "automation setup" line item. For example:

- Lead list build and enrichment: $1,200 flat
- Content research and first-draft outlines: $800 flat
- Custom scraper and data delivery: $1,

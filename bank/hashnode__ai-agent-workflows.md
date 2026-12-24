# AI agent workflows

# Building AI Agent Workflows That Execute Without Me

I stopped copying data between apps manually after I built a system where AI agents handle the handoffs. Instead of me triggering each step, a workflow now receives an input, decides what to do, calls the right tools, and ships the output—without me watching.

An AI agent workflow is a sequence where a language model doesn’t just generate text; it chooses actions. It can query a database, send an email, update a spreadsheet, or hand off to another agent based on the result. I run mine as a mix of autonomous steps and human checkpoints, depending on how much risk is involved.

## My stack

I use four main pieces, and I have not needed to change them in months:

- **n8n**: orchestrates the workflow and connects the apps.
- **OpenAI GPT-4**: does the reasoning and decides which tool to call next.
- **Pinecone**: stores long-term memory so agents remember context across runs.
- **Google Sheets**: acts as the simple database for records and status tracking.

I also use Slack for notifications and an email API for outbound messages. The exact brands matter less than the pattern: an orchestrator, a reasoning model, a memory layer, and a system of record.

## A concrete workflow: inbound lead qualification

Here is the exact flow I use when a new lead submits a form on my site.

**Step 1: Capture.**  
A webhook in n8n receives the form payload: name, email, company, and message. It creates a row in Google Sheets with the status “pending.”

**Step 2: Research agent.**  
An agent takes the company domain, searches for public firmographic data, and writes a one-paragraph summary into the sheet. It also checks whether the domain exists and whether the email format is valid.

**Step 3: Scoring agent.**  
A second agent reads the research summary and assigns a score from 1 to 100. I gave it explicit rules: company size over 50 employees adds points; a generic Gmail address subtracts points; mention of budget in the message adds points.

**Step 4: Routing agent.**  
Based on the score, the workflow branches:
- Score 80 or higher: post to a high-priority Slack channel and create a task in my project board.
- Score 50 to 79: add to a weekly nurture email sequence.
- Below 50: mark as “low priority” in the sheet and take no further action.

**Step 5: Human checkpoint.**  
If the research agent flags missing data or an invalid domain, the workflow pauses and sends me a Slack message. I approve or correct the record, then resume.

The whole process takes about three minutes from form submission to routing. I no longer open the sheet to triage leads by hand.

## What this costs

For a typical month of volume, my API and orchestration costs stay under fifty dollars. Most of that is the reasoning model calls. The research agent is the most expensive step because it makes multiple lookups per lead. I keep costs down by caching company summaries in Pinecone, so if the same domain appears again, the workflow skips the research step entirely.

## The honest limitation

Agents can hallucinate tool parameters or get stuck in a loop if the output does not match what the next step expects. I once had a scoring agent return “high” instead of a number, which broke the routing logic. Because of that, I never let an agent write directly to a customer-facing system or process a payment without a human approval step. The trade-off is speed versus safety: fully autonomous execution is faster, but I keep humans in the loop for anything involving money or personal data.

## How to start

Pick one

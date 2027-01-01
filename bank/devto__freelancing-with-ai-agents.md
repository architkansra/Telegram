# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client project I delegated to an agent was a competitor research job. I used to spend an entire afternoon clicking through websites, copying pricing tables, and formatting a spreadsheet. Now I give the agent a list of URLs and a schema, and it returns a cleaned CSV before I finish my coffee.

I do not sell "AI services." I sell outcomes. The agent is just part of how I produce them faster than I could manually, which means I can charge flat rates instead of hourly rates without cutting my effective pay.

## What I mean by an agent

To me, an agent is a script that decides its own steps. It is not a single chat prompt. It is a loop: the model proposes an action, a tool executes it, the result feeds back into the model, and the model decides whether to continue or stop.

I build mine with CrewAI and LangChain, orchestrated through n8n for scheduling and webhooks. For browser-based tasks I use Apify or Browserbase depending on whether the target site blocks headless traffic. All of it talks to OpenAI or Anthropic over API. My total stack costs under fifty dollars a month in subscriptions plus token usage.

## A concrete workflow: lead enrichment

One repeatable freelance gig I run is B2B lead enrichment. A client gives me a list of 500 company domains. They want each domain's industry, estimated employee count, and a contact email for the marketing lead.

Here is the agent flow I built for it:

1. **Input:** A CSV of domains uploaded to a n8n webhook.
2. **Research agent:** For each domain, the agent searches the company website and LinkedIn, then extracts industry and headcount using a fixed JSON schema.
3. **Contact agent:** A second agent searches for the marketing lead's name and attempts to verify an email pattern using public pages.
4. **Validation gate:** If confidence is below 80 percent, the row is flagged for manual review instead of being written to the output.
5. **Output:** A cleaned CSV delivered to the client, plus a log of flagged rows.

The full run takes about twenty minutes. Token cost is roughly forty cents per 100 domains. I charge a flat $700 per job. The client gets delivery in hours instead of days, and I keep the margin.

## How I price agent work

I never charge by the hour when an agent is doing the heavy lifting. Hourly billing penalizes efficiency. Instead I price by project complexity and delivery speed.

- Simple data enrichment: $500–$900 flat.
- Multi-step research with validation: $1,200–$2,000 flat.
- Custom agent build plus handoff documentation: $2,500 and up.

I include one revision round. After that, changes are billed as a new project. This keeps scope creep from eating the automation margin.

## One honest limitation

Agents are not autonomous employees. They hallucinate, get stuck in loops, and sometimes misread a page layout. I never let an agent send a final deliverable directly to a client. Every output passes through a human review gate. The trade-off is that I gain speed but lose true hands-off execution. I still have to babysit the loop, especially on the first run of a new task.

## Getting started

If you want to freelance this way, start small:

1. Pick one repetitive task you already bill for manually.
2. Record the exact steps you take, including where you make judgment calls.
3. Build an agent that handles only the mechanical parts—searching, scraping, formatting—and flags the judgment calls to you.
4. Run it on five real inputs and compare the output to your manual work.
5. Quote the next client

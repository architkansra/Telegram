# Freelancing with AI agents

# How I Freelance Using AI Agents

I stopped bidding on data entry jobs. Not because the work disappeared, but because I stopped doing it manually. Instead, I build small AI agents that handle the repetitive parts of client projects, then I review the output and deliver it as my own.

An AI agent, in my practice, is a piece of software that receives a goal, breaks it into steps, and uses tools—APIs, databases, web scrapers, or document parsers—to complete those steps without me clicking every button. I am not selling "AI" to clients. I am selling finished work: research reports, cleaned spreadsheets, draft social campaigns, or code scaffolds. The agent is just how I produce it faster.

Here is the workflow I use, with the tools and numbers I actually work with.

## 1. Pick a repeatable task with rigid inputs and outputs

I only automate tasks where I can define success clearly. A bad candidate is "write me a brand strategy." A good candidate is "take this list of 200 company domains, find the marketing decision-maker at each, verify their email, and output a CSV."

When I started, I chose lead research. Manual work took me about four hours per 50 leads. I built an agent that does the same batch in roughly eight minutes.

## 2. Map the manual steps before automating anything

Before I touch code, I write down exactly what I do as a human:

- Open the client spreadsheet
- Visit each company website
- Find the "About" or "Team" page
- Identify the marketing lead
- Search for their email pattern
- Paste results into a clean sheet

If I cannot write those steps in plain language, I cannot automate them. The agent is just a faster version of that same checklist.

## 3. Build the agent with a visual orchestration tool

I use n8n for most of my agent builds. It lets me connect HTTP requests, AI models, and data transformations without writing a custom backend for every client.

My typical stack for a freelance project looks like this:

- **n8n**: workflow orchestration and scheduling
- **OpenAI or Anthropic API**: reasoning and drafting
- **Pinecone or Weaviate**: vector storage if the agent needs to remember client context across jobs
- **Apify or Browserless**: web scraping when the data is behind a website
- **Google Sheets or Airtable**: final output delivery

For the lead research agent, the flow is:

1. Read a row from Google Sheets
2. Scrape the company domain
3. Send the page text to an LLM with a prompt: "Find the marketing director. Output only name and role."
4. Use a second LLM call to guess and verify the email format
5. Write the result back to a new sheet row
6. Pause and send me a Slack notification for approval

The whole build took me about six hours the first time. Now I clone the workflow for new clients in under an hour.

## 4. Add a human approval step before delivery

I never let an agent send work directly to a client. Every output lands in a review queue first. I check for hallucinated names, wrong email formats, or scraped data that looks right but is actually from a competitor's site.

This review step takes me 10 to 15 minutes per batch. Without it, I would spend more time fixing mistakes than I saved by automating.

## 5. Price by outcome, not by hour

When I charged hourly, automation hurt my income. Finishing in eight minutes that used to take four hours meant less money. Now I price by project.

- Lead research batch of 50 verified prospects: $300
- Blog-to-social repurposing agent (one article into five platform

# Freelancing with AI agents

# How I Freelance with AI Agents

I started using AI agents for client work after a lead-generation project ate two weekends. The client wanted 500 qualified contacts from a specific industry. I copied company names from a directory, visited each website, found the decision-maker’s email, and pasted everything into a spreadsheet. By Sunday night I was cross-eyed and halfway through. I billed for 16 hours and felt like I had been robbed by my own process.

That was the last time I did that manually.

Now I treat AI agents as junior subcontractors. I do not use them to write my proposals or talk to clients. I use them to execute deterministic, repetitive sequences: scrape a directory, enrich records with public data, format a CSV, draft a first version of a boilerplate contract, or move items between project boards. The client pays for the outcome. I keep the margin between what I quote and what the agent costs me to run.

## My standard workflow

Step one is task selection. I only hand off work that follows a fixed set of rules. If a task requires judgment calls, taste, or client negotiation, I keep it. Good candidates include data enrichment, list building, content repurposing across formats, and status updates across disconnected tools.

Step two is mapping the manual path. I record myself doing the task once, click by click, and write down every decision point. If I cannot explain the steps to a smart intern in five minutes, the agent will not handle it either.

Step three is choosing the stack. For browser-based work I use Browserbase with Playwright to control sessions. For orchestration I use CrewAI or LangChain, depending on whether I need role-based agents (researcher, writer, reviewer) or a single chain of prompts. I glue everything together with Make or Zapier when I need to move data into Google Sheets, Airtable, or Slack. I keep API keys in a .env file and never commit them to GitHub.

Step four is the sandbox test. I run the agent on ten records while watching the screen. I correct missteps, tighten prompts, and add fallback logic. If the agent hits a login wall or a CAPTCHA, I stop and build a manual checkpoint instead of trying to brute-force it.

Step five is the human gate. Every agent output goes through my review before it reaches a client. I check a random sample against the source, verify email formats, and make sure no private data was logged where it should not be.

Step six is delivery and documentation. I record a short Loom video showing the agent in action and hand the client a one-page SOP. If they want to run it themselves, I sell them the setup. If they want me to keep running it, I charge a monthly retainer.

## Pricing and numbers

I quote flat fees for agent-built deliverables rather than hourly rates, because the agent does not bill by the hour. A lead-list agent that outputs 500 qualified contacts costs the client $600. It takes me about two hours to build and test, and roughly thirty minutes per week to supervise. My effective rate on that project is north of $200 per hour.

For custom integrations—say, syncing a CRM with an invoicing tool through an agent—I charge $900 to $1,400 upfront plus a $150 monthly maintenance fee. The maintenance covers API changes, prompt tuning, and the occasional broken selector on a target website.

My agent costs are low but real. I spend roughly $30 to $80 per month on LLM tokens and browser sessions across active clients. I bake that into my pricing so it never comes out of profit.

## The honest limitation

Agents are brittle. A small change to a website’s HTML, a rate-limit error

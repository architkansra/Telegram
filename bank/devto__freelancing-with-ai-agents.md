# Freelancing with AI agents

# Freelancing with AI Agents: A Practitioner's Guide

I have been freelancing with AI agents for a while, and the workflow feels like a blend of traditional client management and cutting‑edge automation. Below is the exact process I follow, the tools I rely on, and the trade‑off I’ve learned to live with.

## Defining the Scope

1. **Client brief** – I receive a written description of the task, usually in a Google Doc or a Notion page.  
2. **Breakdown** – I split the brief into discrete deliverables, each with a clear acceptance criterion (e.g., “generate a 500‑word blog post with SEO keywords”).  
3. **Estimate** – I calculate the effort in hours. For a typical blog post, I estimate 2 hours of prompt design, 1 hour of generation, and 0.5 hour of revision. I then quote a flat rate (e.g., $60 for the whole piece).

## Choosing the Agent

I use LangChain to orchestrate the workflow because it lets me chain prompts, memory, and external tools without writing a lot of boilerplate code.

1. **Prompt template** – I create a reusable prompt that instructs the model to adopt the client’s tone, include a headline, and embed three relevant keywords.  
2. **Memory** – I enable a simple in‑context memory so the model can keep track of the headline and keyword list across turns.  
3. **Tool integration** – For research‑heavy tasks, I attach a web‑search tool (e.g., SerpAPI) and feed the top results into the prompt.

## Implementation Steps

1. **Set up the environment** – I spin up a lightweight Docker container with Python 3.11, install LangChain, and add the required API keys to a `.env` file.  
2. **Write the script** – The script loads the client brief, builds the prompt, runs the agent, and writes the output to a Markdown file.  
3. **Automated testing** – I run a GitHub Actions workflow that executes a few sample prompts and checks that the output meets length and keyword requirements.  
4. **Review and edit** – I open the generated Markdown in VS Code, run a linter, and manually adjust phrasing if needed. This step typically takes 30 minutes for a 500‑word piece.  
5. **Delivery** – I upload the final file to the client’s Dropbox folder and send an invoice via Stripe.

## Pricing Model

- **Hourly rate** – $30 per hour for the total time spent (setup, prompt design, generation, revision).  
- **Package deals** – For recurring clients, I offer a 10 % discount on the total quoted amount if they commit to a minimum of five projects per month.  
- **Payment terms** – I request 50 % upfront and the remainder upon delivery, using Stripe’s “payment link” feature.

## Tools Overview

| Category | Tool | Why I chose it |
|----------|------|----------------|
| Orchestration | LangChain | Flexible chaining, built‑in memory, easy API |
| Note‑taking | Notion | Central place for briefs, task lists, and client communication |
| Version control | GitHub | Tracks script changes, triggers CI testing |
| Payments | Stripe | Instant invoicing, automatic receipt generation |
| Editing | VS Code | Integrated terminal, markdown preview, extensions for linting |

## One Honest Limitation

The biggest trade‑off I’ve encountered is the **time spent on prompt engineering**. Crafting a prompt that consistently yields high

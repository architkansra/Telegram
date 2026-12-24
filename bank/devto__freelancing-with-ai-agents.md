# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and Workflow

I use AI agents to execute bounded freelance tasks that used to consume entire workdays. The shift changed how I price projects, how fast I deliver, and which clients I take on.

## What I delegate to agents

I do not use agents to write final articles or ship production code without review. I use them for scoped, repeatable work:

- Scraping public business directories and enriching contact lists
- Converting discovery call transcripts into project scopes and proposals
- Generating first-draft HTML/CSS from Figma design exports
- Auditing page titles and meta descriptions across a client site
- Formatting raw data into client-ready spreadsheets

Each agent handles one job. It receives input, produces output, and stops. I review everything before the client sees it.

## My stack

- **Language:** Python
- **Agent framework:** CrewAI
- **LLM access:** API keys from model providers
- **Browser automation:** Playwright
- **Scheduling and webhooks:** n8n
- **Client delivery:** Email and shared Google Drive folders

This stack costs me under $50 per month in software and API usage, excluding my own time.

## A concrete example

A client hired me to build a lead list for a local services business. I configured an agent to:

1. Search ten public directories for businesses in a specific ZIP code and industry.
2. Visit each business website and extract the contact email and service categories.
3. Score each lead based on whether the site had a contact form and a mobile-friendly layout.
4. Export a CSV with name, website, email, and score.

The agent processed 200 directories and returned 42 qualified leads in about eight minutes. Doing the same work manually took me roughly four hours on previous projects. I billed the client $600 for the list. My direct cost was under $2 in API tokens.

## How I price agent-assisted work

I stopped billing hourly for tasks an agent can perform. Instead, I use project-based pricing tied to the deliverable.

For example, a landing page project:
- Client pays $1,800 flat.
- Agent builds the first draft from design files in about 30 minutes.
- I spend three hours reviewing, refining, and deploying.
- Total delivery time: three days instead of ten.

My effective rate rises because the client pays for the outcome, not my keystrokes. I still bill hourly for strategy calls, complex debugging, and custom integrations that fall outside agent capabilities.

## My standard workflow

1. **Contract and deposit:** Client signs and pays 50 percent upfront.
2. **Discovery:** I record a 30-minute call with client consent.
3. **Agent intake:** I feed the transcript and client brief into a proposal agent. It outputs a scope document, tech stack, and milestone list.
4. **Review:** I edit the scope, add assumptions, and send it to the client for approval.
5. **Execution:** Relevant agents generate drafts, data, or code. I review each output in a local environment before pushing anything live.
6. **Delivery:** I upload files, transfer accounts, and invoice the remaining 50 percent.

## One honest limitation

Agents fail silently. A scraper might return empty fields because a website changed its class names, or a proposal agent might hallucinate a deliverable I cannot actually provide. I have shipped incorrect data to clients twice because I trusted the output without a spot check. Now I treat every agent result as a first draft that requires human verification. The time saved is real, but the oversight cannot be automated away.

## Getting started

Pick one repeatable task in your freelance work. Build an agent that handles only that task. Measure the time difference between manual and agent

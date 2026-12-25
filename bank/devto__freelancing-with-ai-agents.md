# Freelancing with AI agents

# Freelancing With AI Agents: My Setup and Pricing

I was spending six hours a week copying data from client invoices into spreadsheets. That changed when I stopped treating AI as a chatbot and started treating it as an employee.

An AI agent, in my practice, is a large language model connected to tools that can act toward a goal without me clicking every button. It does not just answer questions. It can open a browser, read a webpage, update a database, and draft an email. I build these agents for clients and charge for the outcome, not the hours.

Here is how I do it, what I charge, and where it breaks down.

## The workflow I use for every client build

I follow the same four-step process whether the client needs lead research, content repurposing, or invoice reconciliation.

**Step 1: Define the goal and the human checkpoint**
I write down exactly what success looks like. For one client, success meant extracting contact names and pricing tiers from 200 competitor websites and saving them to a Google Sheet. I also decided where a human must review the output. In my case, the agent drafts the rows, but I approve them before they go into the client’s CRM.

**Step 2: Pick the tools**
My current stack is mostly stable across projects:
- **Browser automation:** Playwright or Puppeteer for navigating sites and extracting DOM elements.
- **Agent framework:** LangChain or CrewAI to chain prompts, tools, and memory together.
- **LLM provider:** OpenAI API or Anthropic API, depending on whether I need stronger reasoning or larger context windows.
- **Orchestration:** n8n or Make to trigger runs on a schedule or via webhook.
- **Storage:** Supabase or Airtable to keep extracted data and conversation history.

**Step 3: Build and test on a sample**
I never build for 1,000 records on day one. I run the agent on 10 records first. I check every extraction manually. If the agent invents a phone number or skips a pricing tier, I tighten the prompt or add a validation step. This sample phase takes about two hours and saves me from debugging hundreds of bad rows later.

**Step 4: Handoff with a review layer**
I deliver the agent as a script the client can run, plus a short document explaining how to trigger it and where to click “approve.” I do not hand over fully autonomous systems that write directly to production databases without a human in the loop.

## What I charge and how long it takes

I price agent builds as fixed-project work, not hourly. My typical range is **$800 to $1,200 per agent**, depending on the number of tools and the complexity of the validation logic.

A standard build takes me **8 to 12 hours** total:
- Scoping and tool selection: 2 hours
- Coding and prompt engineering: 5 hours
- Testing on sample data: 2 hours
- Documentation and handoff: 2 to 3 hours

The same work done manually by a virtual assistant would take **40-plus hours** and cost the client more over time. My API costs per run are usually **$15 to $30**, which I either absorb or pass through as a line item depending on the contract.

## One honest limitation

Agents fail silently. A website changes one CSS class, and the scraper returns empty fields. The agent does not stop; it confidently invents a plausible-looking price or email address and moves to the next record. I have sent clients bad data because I trusted the output too much.

Now I require a review step before any agent output reaches a client’s end system. The agent drafts; a human verifies. That trade-off means the system is not fully hands-off, but it keeps my error rate near zero and protects my reputation.

## Why this changes freelancing

The freelancers who benefit from AI agents are not the ones who write the cleverest prompts. They are the ones who

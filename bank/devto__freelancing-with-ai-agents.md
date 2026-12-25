# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and Pricing

I bill $175 per hour for freelance automation work. My clients usually buy flat-fee projects, not hourly contracts, but my effective rate depends on how much I can delegate to AI agents. I use agents to handle repetitive execution—scraping, formatting, first-draft writing, data enrichment—while I handle architecture, prompt design, and quality control.

Here is how I structure the work.

## What I mean by an AI agent

To me, an agent is not just a chatbot. It is a program that can decide which tools to call, chain multiple steps together, and retry when something fails. I build mine with Python, an LLM API, and a lightweight orchestration library. The agent receives a goal, breaks it into subtasks, executes them, and returns a structured result for my review.

## My standard project workflow

**Step 1: Define the boundary.**  
I write down exactly what the agent is allowed to do and what requires human sign-off. For example, an agent can draft personalized outreach emails, but I always approve the final copy before it is sent.

**Step 2: Write the system prompt.**  
I create a strict prompt that defines the agent's role, available tools, output format, and failure handling. I include examples of good and bad outputs so the agent knows what success looks like.

**Step 3: Build the tool layer.**  
I connect the agent to the tools it needs: a web scraper, a CRM API, a spreadsheet writer, or a document parser. Each tool is a small Python function with a clear schema the agent can call.

**Step 4: Run with human-in-the-loop review.**  
I never let an agent ship directly to a client without my review. I run the agent in a staging environment, inspect the outputs, and correct errors before the work reaches the client.

**Step 5: Deploy and monitor.**  
For recurring tasks, I set up the agent on a schedule or trigger it through a webhook. I log every run so I can audit what the agent did and why it made specific decisions.

## Tools I use

I keep the stack small. I write agent logic in Python and call an LLM API directly. For orchestration I use a library that supports tool use and state management. I store structured results in PostgreSQL and push notifications to Slack when an agent needs my attention. For scraping I use a headless browser with stealth plugins, and for document parsing I use a dedicated PDF-to-text library. The exact brands matter less than keeping each tool replaceable.

## Pricing and numbers

I price by project value, not by hours saved. A lead-generation agent that researches prospects and drafts first-contact messages typically sells for $1,500 to $3,000. A customer-support triage agent that categorizes tickets and suggests replies sells for $3,000 to $6,000. Manual versions of these projects used to take me twenty to forty hours. With agents, delivery time drops to five to ten hours, mostly spent on prompt engineering and review. My clients pay for the outcome, and I keep the efficiency gain.

## The honest limitation

Agents hallucinate edge cases. I once had an agent invent a client contact name and insert it into a cold email draft. Because of that, I spend roughly thirty percent of my project time auditing agent outputs and writing fallback rules. I cannot fully automate client-facing deliverables without a human review step, and I tell clients that upfront.

If you are freelancing in any technical or creative field, the skill is not just using AI. It is designing systems where AI does the repetitive work and you retain final authority over quality.

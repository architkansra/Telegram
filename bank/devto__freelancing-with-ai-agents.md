# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work Without Replacing Myself

I started using AI agents for freelance work after a client asked me to rebuild the same lead-scoring spreadsheet three times. The logic never changed, but the source data did, and I was tired of copying rows by hand. That project became my first agent: a script that reads incoming form submissions, researches each company, scores the lead, and writes the result to a shared sheet. It took me about fourteen hours to build and test. The client paid a flat project fee of $1,800 and now pays me a monthly retainer of $400 to keep it running.

Here is how I actually do this work, the stack I use, and where it falls short.

## What I mean by an agent

To me, an agent is not just a chatbot. It is a program that takes a goal, decides which steps to take, calls external tools when needed, and reports back. It can browse a website, query a database, draft an email, or update a CRM without me clicking every button. I still write the instructions and approve the critical outputs, but the routine execution happens without me.

## My stack

I keep the toolbox small so I do not spend more time maintaining infrastructure than delivering work.

- **Language:** Python
- **Agent framework:** CrewAI (I have also used LangChain and AutoGen, but CrewAI’s role-based setup maps cleanly to client deliverables)
- **LLM provider:** OpenAI API and Anthropic API, depending on whether the task needs strong reasoning or long-context document reading
- **Vector database:** Pinecone, for clients who need agents to search through their own PDFs or support tickets
- **Orchestration:** n8n, for triggering agents on webhooks or schedules
- **Communication:** Slack notifications and email via SendGrid
- **Payments:** Stripe invoices for project fees and retainers

## A concrete project example

One client runs a small e-commerce brand and needed competitor price monitoring across five retail sites. Previously, a virtual assistant spent roughly six hours each week checking pages manually.

I built an agent that:
1. Visits the competitor URLs on a schedule.
2. Extractes price and stock status using a scraping tool.
3. Compares the data against the client’s own pricing.
4. Drafts a Slack message when a competitor drops below a threshold.
5. Logs everything to a Google Sheet for the client’s records.

Build time: sixteen hours. Project fee: $2,200. Ongoing maintenance: $300 per month. The client saves roughly five hours of labor weekly, and I earn recurring revenue for something that runs in the background.

## My workflow, step by step

**1. Pick a task with clear rules and messy repetition.**
Good candidates: lead enrichment, content summarization, invoice categorization, support ticket triage. Bad candidates: anything requiring high-stakes legal judgment or unpredictable creative direction.

**2. Map the workflow on paper before touching code.**
I draw the inputs, the decisions, the tools, and the outputs. If I cannot explain the process in five steps, the agent will fail.

**3. Build a single-agent prototype first.**
I start with one agent and one tool—usually web search or a CSV reader. I run it manually five times and inspect every output. If the hallucination rate is above ten percent, I tighten the prompt or change the model before adding complexity.

**4. Add tools one at a time.**
Each new tool is a new failure point. I add a database connection, test it, then add email sending, then add scheduling. I never deploy a multi-tool agent on day one.

**5. Insert human-in-the-loop checkpoints.**
For client-facing work, the agent

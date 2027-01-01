# AI agent workflows

# Building AI Agent Workflows That Run Unsupervised

I started building AI agent workflows after I got tired of copying and pasting between my CRM, my notes, and my invoice generator. The first version took three hours to set up and broke every time the LLM changed its output format. After running about forty production workflows across client onboarding, content research, and expense reconciliation, I settled on a pattern that works without babysitting.

## What I mean by "agent workflow"

An agent workflow is not just a chatbot with a fancy prompt. It is a directed graph where language models decide which tool to call next, based on the output of previous steps. Unlike a static prompt chain, an agent can loop, skip steps, or flag a result for human review before moving forward.

The difference matters. A static chain fails hard when one step returns unexpected data. An agent workflow can detect that failure, retry with a different tool, or route the exception to a queue.

## My stack

I use a small, repeatable set of tools:

- **CrewAI** for role-based agent orchestration. I define agents with names like "Researcher," "Enricher," and "Writer," each with a specific goal and a backstory that constrains behavior.
- **LangChain** when I need a custom state machine rather than a role-based crew.
- **OpenAI GPT-4** or **Claude** for reasoning, depending on which model handles the task more cheaply.
- **Pinecone** for vector memory when the workflow needs to remember context across runs.
- **n8n** as the glue between webhooks, databases, and email.
- **Python** for custom tool wrappers that scrape websites, validate email formats, or query internal APIs.

## A concrete workflow: lead qualification

Here is the exact flow I run for inbound sales leads.

**Step 1: Trigger.** An inbound email hits a webhook in n8n. The payload includes sender address, subject, and body text.

**Step 2: Researcher agent.** This agent extracts company name, domain, industry, and estimated company size from the email body. It also runs a domain lookup to verify the company exists. Output is a structured JSON object.

**Step 3: Enricher agent.** The agent queries a B2B data provider for firmographic data: employee count, revenue range, tech stack, and funding stage. If the data provider returns nothing, the agent retries once with a domain-only query.

**Step 4: Qualifier agent.** This agent compares the enriched data against my ideal customer profile. Rules include: 50 to 500 employees, SaaS or fintech industry, headquartered in North America, and not a direct competitor. It outputs a score from 0 to 100 and a one-sentence rationale.

**Step 5: Branching.** 
- Score above 70: the Writer agent drafts a personalized outreach email using the research and enrichment data. The draft lands in my draft folder for review. It is never sent automatically.
- Score below 70: the lead is logged to a Google Sheet labeled "nurture" and the workflow ends.

**Step 6: Human checkpoint.** I review the draft, edit if necessary, and send. The agent logs whether I sent, edited, or rejected the draft so it can learn which patterns lead to acceptance.

## Numbers I track

- **Setup time:** roughly six hours for the first version of a new workflow. Cloning it for a different client takes about forty-five minutes.
- **Cost per run:** between $0.08 and $0.22 in API tokens, depending on email length and how many enrichment lookups are required.
- **Routing accuracy:** about 85 percent of leads are routed to

# AI agent workflows

# I Build AI Agent Workflows That Run Unattended

The first agent I built cost me $87 in API fees and never finished its job. It was supposed to scrape a directory, summarize each page, and write a CSV. Instead, it looped through the same three URLs for two hours because the summary step kept failing validation. I learned that an agent is not a smarter script. It is a nondeterministic loop that needs guardrails, or it will burn through your budget while accomplishing nothing.

## What I mean by agent workflow

To me, an agent workflow is an LLM wrapped in a loop with tools, memory, and a stopping condition. The model proposes an action, the system executes it, the result is fed back, and the model decides what to do next. That loop repeats until the task is marked complete or a hard limit is hit.

A typical run looks like this:

1. **Plan** – The agent breaks the goal into steps.
2. **Act** – It calls a tool: search a database, fetch a URL, run a calculation, or send an email.
3. **Observe** – The tool output is appended to the context.
4. **Reflect** – The model decides whether the step succeeded or if it needs a different approach.
5. **Revise** – It adjusts the plan and acts again.

Without step 5, you just have a prompt chain. With it, you have an agent.

## The stack I use

I keep the stack boring so I can debug it at 3 a.m.

- **Language:** Python
- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained control over state (LangGraph) or a faster role-based setup (CrewAI)
- **LLM access:** Direct API calls to a foundation model; I do not rely on a single vendor’s hosted agent platform
- **Short-term memory:** The conversation context window, trimmed to the last 10 turns to control cost
- **Long-term memory:** PostgreSQL with pgvector for storing document embeddings and past outcomes
- **Tools:** Python `requests` for HTTP, `psycopg2` for database queries, and `smtplib` for email
- **Logging:** JSON lines written to disk, plus a simple SQLite table that logs every tool call, token count, and exit status

I run the whole thing inside a Docker container so the environment is identical whether I am testing locally or deploying to a server.

## A concrete workflow I run regularly

I use this pattern to process inbound lead forms. The goal is: receive a lead, enrich it with public company data, score it, and draft a personalized outreach email.

Here is the actual flow:

1. **Ingest** – A webhook drops a JSON payload into a PostgreSQL table. Fields: name, email, company, website, message.
2. **Enrich** – The agent calls a search tool with the company name and website. It looks for industry, approximate headcount, and recent funding signals. I cap this at three search queries per lead to avoid runaway costs.
3. **Score** – The agent assigns a score from 1 to 100 based on firmographic fit and message intent. I prompt it to output only a JSON object: `{"score": 72, "reason": "mid-market SaaS, mentioned integration pain"}`.
4. **Draft** – If the score is above 60, the agent writes a 150-word email using the enriched context. If below 60, it logs a rejection reason and stops.
5. **Review** – The draft email is saved to a `pending_review` table. A human reads it and clicks send. The agent never sends email automatically.

Numbers from

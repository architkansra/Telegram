# Freelancing with AI agents

# Freelancing With AI Agents: My Client Workflow

I started using AI agents for client work after I lost a bid because my quote was too high. The project was a routine content audit: crawl 200 pages, extract metadata, flag broken links, and summarize findings. I quoted $1,200 and two weeks. A competitor did it in three days for $400 using automation. I did not copy them exactly, but I rebuilt my process around agent pipelines. Now I run most repeatable freelance work through agents and keep the human layer for judgment, client calls, and final quality control.

## What I mean by "agent"

An agent is not just a chatbot. It is a script that decides which tool to call next based on output from the previous step. In my setup, an agent can open a headless browser, scrape a page, write the result to a database, read that database, and draft an email—all without me clicking a button for each step. I use Python for the orchestration layer, PostgreSQL for state, and a task queue so jobs do not collide. I pay for LLM API tokens per project and bill the client a flat project fee plus a small platform surcharge.

## My five-step workflow

### 1. Define the deliverable, not the task

Before I write any agent code, I write down exactly what the client receives. For a recent SEO briefing job, the deliverable was a spreadsheet with three columns: target keyword, top three competing URLs, and a 50-word content gap summary. I did not tell the agent to "research SEO." I told it to produce those three columns for a list of 40 URLs.

### 2. Break the job into atomic agent tasks

I split the deliverable into steps that can fail independently:

- Task A: Fetch page HTML and extract visible text.
- Task B: Send text to an LLM with a strict prompt that returns JSON only.
- Task C: Validate JSON schema. If invalid, retry once with a corrected prompt.
- Task D: Write valid rows to PostgreSQL.
- Task E: Export the table to CSV and email it to the client.

If Task B fails, the pipeline stops and alerts me. I do not let a bad scrape propagate into a bad invoice.

### 3. Build human checkpoints

I never send raw agent output to a client. Every agent pipeline has a review step where I open the database table, spot-check 10 percent of rows, and fix obvious errors. For writing tasks, I read the final draft aloud before delivery. This checkpoint takes 15 to 30 minutes per project, but it prevents the kind of hallucinated statistic that destroys client trust.

### 4. Run and monitor

I launch the agent from a cron job or a webhook, depending on whether the job is scheduled or triggered by a client upload. I watch the logs for the first 10 runs of any new pipeline. After that, I check in once a day until the project ends. If an agent gets stuck in a retry loop, I kill it and do the step manually rather than burning API tokens.

### 5. Deliver and document

I send the client the file they expected, plus a one-page note explaining what was automated and where I manually reviewed. I keep the agent code and the prompt templates in a private Git repository so I can reuse them for the next client with similar needs.

## A concrete example

A client hired me to audit 150 local business listings for inconsistent phone numbers and addresses. Doing it manually would have taken roughly 25 hours at my usual rate. I built an agent that:

1. Read the business names from a CSV.
2. Searched each name on a maps API.
3. Compared the returned address and phone to the client's master

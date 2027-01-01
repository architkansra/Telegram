# Freelancing with AI agents

# How I Freelance Using AI Agents

I started outsourcing parts of my freelance work to AI agents after I missed a deadline because I spent six hours formatting a client spreadsheet. That was the moment I realized I was selling my time on tasks that didn’t require my judgment, only my patience.

An AI agent, in my setup, is different from a chatbot. A chatbot answers questions. An agent takes a goal, breaks it into steps, and uses tools—email, a database, a code interpreter, a browser—to complete pieces of the work without me clicking every button. I still steer it, but I no longer do the manual labor between decisions.

Here is the system I use, the tools I rely on, and the trade-off I accept.

## The workflow I run for clients

I divide my freelance work into three buckets: prospecting, delivery, and reporting. Agents handle the repetitive middle layers of each.

### 1. Prospecting and outreach
I used to spend Monday mornings copying LinkedIn profiles into a spreadsheet and writing individual emails. Now I run an agent that:

- Reads a list of target domains I paste into a Google Sheet.
- Scrapes the public contact page and the company’s about page.
- Writes a three-sentence outreach email referencing a specific detail from the site.
- Drafts the email in my draft folder but does not send it.

I review each draft, change one or two sentences, and send. The agent saves me roughly four hours per week. I built this with n8n for orchestration, an LLM API for writing, and a simple headless browser for scraping. I pay about $30 per month in API costs for this workflow.

### 2. Project delivery
This is where I bill for outcomes, not hours. A client hired me to clean and categorize 2,000 rows of messy vendor data. Doing it by hand would have taken two days. Instead, I:

- Exported the data to CSV.
- Wrapped the file in a Python script that sends batches to an LLM with strict formatting rules.
- Used the LLM to normalize names, fix capitalization, and tag each row with a category.
- Imported the cleaned file back into the client’s CRM.

I charged $1,200 for the project. The agent execution took twenty minutes. My actual work was writing the prompts, validating a sample of 50 rows, and fixing edge cases the agent flagged as uncertain. I delivered in four hours total.

For coding freelance work, I use agents to generate boilerplate and write unit tests. I never let an agent push to production. It writes the code; I review it, run the tests, and deploy.

### 3. Client reporting
After a project ends, clients usually want a summary of what was done and what to maintain next. I feed the project notes, commit history, and deliverables into an agent that produces a one-page handoff document. I edit it for tone and send it as a PDF. This takes ten minutes instead of two hours.

## The stack I actually use

- **Orchestration:** n8n or Make, depending on whether I need self-hosting or cloud convenience.
- **LLM reasoning:** A self-hosted model via Ollama for sensitive client data, plus a commercial API for general drafting.
- **Memory/context:** Pinecone or a local vector database so the agent remembers client preferences across projects.
- **Storage:** Google Sheets for input/output, Notion for the final client handoff.

I do not recommend buying an expensive “agent platform” if you are just starting. I started with a single n8n workflow and one API key. Expand only when a task repeats at least three times.

## How I talk to clients about it

I disclose that I use automation. I

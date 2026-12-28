# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What Actually Breaks

I started using AI agents for client work after a data-entry project took three weekends and still had errors. I built a small agent to pull invoices from emails, validate line items against a spreadsheet, and draft reconciliation notes. The client paid $1,200 for the job. The agent completed the processing in about 20 minutes. I spent the remaining time reviewing output and billing for the result, not the hours.

That is the core shift: you stop selling time and start selling verified outcomes.

## What I mean by an agent

In my practice, an agent is an LLM connected to tools and allowed to loop until a task reaches a defined state. It is not a chatbot in a browser window. It can read an inbox, query a database, write a file, call an API, evaluate its own output, and correct mistakes without me clicking "continue" at every step.

## My current stack

- **LLM provider:** Anthropic Claude via API for complex reasoning; OpenAI GPT for strict formatting tasks
- **Orchestration:** CrewAI to define roles, tasks, and handoffs between agents
- **Memory and retrieval:** Supabase with pgvector for client-specific context
- **Automation glue:** Make.com to trigger runs from webhooks, form submissions, or new rows in a Google Sheet
- **Deployment:** Railway for containerized agent services
- **Observability:** Custom structured logging plus Sentry for error tracking

Total monthly tooling cost runs between $80 and $150 depending on API volume, which I pass through as a line item or absorb into the project fee.

## A repeatable workflow

Here is the exact sequence I use for a typical client engagement:

**1. Define the boundary.**  
I write one sentence describing what success looks like. Example: "Given a purchase order PDF and a vendor catalog, output a CSV of matched SKUs, flagged discrepancies, and a confidence score for each row." If I cannot write that sentence, I do not build the agent.

**2. Map the tools.**  
I list every external system the agent needs: email, spreadsheet, API, file storage, or database. I create read-only credentials where possible and never give an agent write access to production systems without a human approval step.

**3. Build the agent crew.**  
I assign roles. One agent extracts data. A second agent validates against business rules. A third agent formats the final deliverable. I set a maximum of five loops per task to prevent runaway token usage.

**4. Run a pilot with synthetic data.**  
I generate 50 fake records that mimic the client's actual messiness: missing fields, odd date formats, duplicate entries. I measure accuracy and cost per record before touching real client data.

**5. Add a human-in-the-loop gate.**  
The agent drafts output to a review folder or a Notion database. I or the client reviews and approves before anything is sent downstream. This catches hallucinations and protects the relationship.

**6. Price by the outcome.**  
I quote a flat project fee based on the value of the result, not an hourly estimate. For the invoice reconciliation job, I charged $1,200. The agent runtime cost me roughly $4 in API calls. My margin came from owning the system, not from selling my typing speed.

## Numbers I track

- **Cost per task:** I calculate total API spend divided by completed jobs. If it exceeds 5 percent of the project fee, I optimize prompts or switch models.
- **Error rate:** I sample 10 percent of agent outputs manually. If the error rate climbs above 2 percent, I tighten validation rules or add another review agent.
- **Turnaround time:**

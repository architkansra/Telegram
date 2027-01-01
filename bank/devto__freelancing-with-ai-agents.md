# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client who hired me to ship an agentic workflow ran a freight brokerage. They needed carrier onboarding packets assembled from PDFs, spreadsheets, and email threads. I quoted $4,200 for the build and delivered it in twelve days. Three of those days were spent writing prompts and defining handoffs between agents; the rest was standard integration work. I now bill $95 an hour for agent-assisted freelance projects, and I estimate that agents handle roughly 60 to 70 percent of the first-pass labor on research, drafting, and data extraction.

Here is how I structure the work, what I use, and where it falls short.

## What I mean by agents

I do not mean a chatbot that answers questions. I mean a multi-step system where an LLM is given a goal, a set of tools, and permission to loop until the goal is met. One agent might scrape a vendor website, another might summarize the findings into a Notion page, and a third might draft the client email. I review the output before anything goes live.

## My stack

I keep the toolbox small so I do not spend more time maintaining infrastructure than doing billable work.

- **Orchestration:** LangGraph or CrewAI, depending on whether I need strict control loops or role-based collaboration
- **LLM provider:** OpenAI API for complex reasoning, Anthropic API for long-context document review
- **Vector store:** Pinecone for semantic search over client documentation
- **Glue:** Make.com for scheduled triggers and Slack notifications
- **Storage:** Supabase for structured outputs, Notion for client-facing deliverables
- **Deployment:** A $20-per-month VPS running Docker, plus GitHub for version control

Total monthly tooling cost sits around $110, not including API usage, which I bill to the client as a line item.

## A typical project flow

Last quarter I built a system for a marketing consultant who needed competitive briefs on new prospects. The workflow looked like this:

1. **Ingestion.** A Make scenario watches a Google Sheet. When a new domain is added, it triggers a Python script.
2. **Research agent.** An agent queries the company website, pulls the pricing page and about page, and stores the text in Supabase.
3. **Synthesis agent.** A second agent reads the stored text, compares it against the client’s service catalog, and writes a one-page brief in Markdown.
4. **Review gate.** The brief lands in a Slack channel. I read it, fix hallucinated pricing figures, and click approve.
5. **Delivery.** An approved brief is pushed to the client’s Notion workspace and emailed as a PDF.

The consultant pays me $3,800 upfront plus $600 a month for maintenance. Without the agents, I would have written each brief manually at roughly two hours apiece. The system produces a first draft in under ten minutes. My job is now editing and oversight, not blank-page writing.

## Pricing the work

I stopped billing purely by the hour for agent projects. Clients do not want to pay for the three seconds an LLM takes to summarize a document. Instead I use value-based pricing:

- **Discovery and mapping:** flat $1,200
- **Agent build:** flat $2,500 to $6,000 depending on tool count and complexity
- **Monthly retainer:** $400 to $900 for monitoring, prompt tuning, and API cost pass-through

This protects me when the agent does in ten minutes what used to take me ten hours.

## One honest limitation

Agents are confidently wrong in ways that look correct. A research agent once invented a phone number for a vendor because it

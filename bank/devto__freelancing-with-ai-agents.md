# Freelancing with AI agents

# Freelancing With AI Agents: My Work

I was quoting a client for a lead-list project. The manual version—visiting websites, finding contact emails, checking whether the company used Shopify, and writing a one-line intro—was going to take me about two days. I told the client it would cost $800 and deliver in three business days. Instead, I built an agent workflow that did the research and drafting in twenty minutes. I reviewed the output, made corrections, and delivered the same list in an afternoon. The client paid the same $800. I kept the margin.

That is the core of freelancing with AI agents: you sell outcomes, not hours, and you use agents to handle the repeatable middle so you can focus on the parts that require judgment.

## What I mean by an agent

I do not mean a chatbot that answers questions in a sidebar. I mean a program that takes a goal, breaks it into steps, calls tools, checks its own work, and only hands me the result when it hits a confidence threshold—or when it needs a human to make a decision.

For my freelance work, an agent usually looks like this:

1. **Input:** A client sends a spreadsheet, a URL list, or a brief.
2. **Planning:** The agent splits the job into subtasks (scrape, classify, draft, format).
3. **Execution:** It calls APIs, reads pages, and writes intermediate files.
4. **Review:** It flags anything it is unsure about.
5. **Human checkpoint:** I review the flags and the final output before delivery.

## The stack I actually use

I keep the stack boring so I do not spend my billable time maintaining infrastructure.

- **Orchestration:** n8n or Make.com. I use these to connect triggers (a new row in Google Sheets, a webhook from a client form) to actions.
- **Reasoning/model:** Anthropic’s Claude for writing and synthesis, OpenAI’s GPT models for structured extraction. I switch based on which is better for the task, not because one is trendy.
- **Search and browsing:** Serper.dev or the built-in scraping tools in n8n. The agent pulls public pages, reads contact sections, and extracts email patterns.
- **Storage:** Google Sheets for client deliverables, Airtable when I need relational data, and GitHub for any code the agent writes.
- **IDE:** Cursor for writing and debugging the small scripts that glue the agent together.

A typical agent run costs me between $0.30 and $1.50 in API tokens, depending on volume. I do not pass that cost to the client as a line item; it is folded into my project fee.

## A repeatable workflow I use for clients

Here is a concrete example of a service I sell: niche B2B lead research.

**Step 1: Intake.** The client fills out a Typeform with their target industry, company size, and the specific problem they solve. The form dumps responses into a Google Sheet.

**Step 2: Discovery.** An n8n workflow reads each target domain, checks for a contact page or team page, and saves the HTML.

**Step 3: Extraction.** Claude reads the HTML and pulls out names, roles, and email addresses where publicly listed. If a page has no contact info, the agent marks it "manual review" instead of guessing.

**Step 4: Enrichment.** For companies without listed emails, the agent guesses the likely email format (first.last@domain.com) based on the domain pattern and flags it as unverified.

**Step 5: Drafting.** The agent writes a two-sentence outreach line for each lead, referencing something specific from the company’s site.

**Step 6: My review.** I open the sheet,

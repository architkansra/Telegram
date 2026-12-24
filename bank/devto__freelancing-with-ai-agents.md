# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a steady stream of income by offering AI‑driven services to small businesses and solo entrepreneurs. Below is the workflow I follow, the tools I use, the rates I charge, and the trade‑off I manage.

## Defining the Service

I specialize in creating custom AI agents that automate repetitive tasks such as data extraction, email drafting, and simple web scraping. My pricing model is hourly: $30 per billable hour, with a minimum project fee of $500. Most engagements require roughly fifteen hours of work, which translates to a three‑week delivery window.

## Setting Up the Agent Framework

1. **Choose a language model API** – I use OpenAI’s GPT‑4 API. The cost is $0.03 per 1,000 tokens, which for a typical 2,000‑token context stays under $0.06 per interaction.  
2. **Orchestrate with LangChain** – I install LangChain via `pip install langchain` and create a simple chain that feeds user prompts to the model and returns structured JSON.  
3. **Integrate with external tools** – For web‑scraping tasks I embed a Selenium script inside the agent, and for spreadsheet manipulation I use the Google Sheets API through `gspread`.  
4. **Version control** – All code lives in a private GitHub repository; I tag each client‑specific branch with a descriptive name.

## Prompt Engineering

I design prompts that include:
- A clear role instruction (“You are a data extraction specialist”).
- Input format specification (e.g., “Provide the output as a JSON array with keys `title` and `url`”).
- Constraint reminders (e.g., “Do not exceed 500 characters per item”).

Testing shows that a well‑crafted prompt reduces the need for post‑processing edits by about 40 %.

## Building a Portfolio

I create three sample agents and publish them on a public GitHub Pages site:
- **InvoiceBot** – generates invoice PDFs from CSV data.
- **EmailScheduler** – drafts and schedules follow‑up emails using Gmail API.
- **ResearchSummarizer** – extracts key points from PDF articles and returns a bullet list.

Each demo includes a short video (under two minutes) and a README that outlines the setup steps. The portfolio site receives roughly one hundred visits per month, leading to inbound inquiries.

## Acquiring Clients

I list my services on Upwork and on a niche freelance board that focuses on AI automation. My profile highlights:
- “Custom AI agents built with LangChain and GPT‑4.”
- “Turnaround: 2–3 weeks per project.”
- “Rate: $30/hour, minimum $500.”

I respond to each inquiry within 24 hours, share a brief project scope, and send a provisional quote. Once the client approves, I issue an invoice via Stripe and begin work.

## Workflow and Time Management

- **Kick‑off call (30 minutes)** – Clarify requirements, define deliverables, and agree on milestones.
- **Development sprint (10 hours)** – Write and test the agent code, iterate on prompts.
- **Quality review (2 hours)** – Run the agent on a live dataset, verify output accuracy.
- **Delivery (1 hour)** – Package the final code, documentation, and a short usage guide.

Overall, I allocate about fifteen hours per client, which fits comfortably into a standard workweek.

## Honest Limitation

The biggest trade‑off is the cost of the language model API. For projects that require extensive token usage — such as processing long PDFs or large

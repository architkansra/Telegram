# Freelancing with AI agents

# Freelancing with AI Agents

I have been freelancing for many years, and I added an AI agent to my toolkit to handle repetitive tasks. The agent runs on the GPT‑4 API via the OpenAI Python client, and I orchestrate its actions with LangChain. My workflow lives in a GitHub repository that triggers a daily GitHub Action to refresh prompt templates.

## Setting Up the Agent

1. Create a new Python virtual environment and install the required packages:

```bash
python -m venv venv
source venv/bin/activate
pip install openai langchain python-dotenv
```

2. Store your API key in a `.env` file:

```
OPENAI_API_KEY=sk-...
```

3. Write a simple script that loads the key, creates a LangChain agent, and defines a function `generate_proposal(client_name, project_description)`. The function calls the agent with a prompt that asks for a concise proposal outline, a pricing table, and a timeline.

4. Test the script locally. Example output:

```
Proposal for Acme Corp
- Scope: website redesign
- Deliverables: wireframes, UI mockups, final code
- Price: $50 per hour, estimated 20 hours
- Timeline: 4 weeks
```

## Integrating AI into Proposals

- **Step 1:** Pull client details from a Google Sheet using the `gspread` library.
- **Step 2:** Feed the client name and project description into `generate_proposal`.
- **Step 3:** Use the `markdown` library to format the agent’s response into a PDF with `weasyprint`.
- **Step 4:** Send the PDF via the Gmail API with a personalized cover letter.

I charge $50 per hour for my services, and the AI reduces the time I spend drafting proposals from roughly 6 hours to about 1.5 hours per client. In a typical month I handle 8 projects, which translates to an extra $300 in billable hours.

## Managing Client Communication

The agent also drafts follow‑up emails. I feed it the last email thread, and it suggests a concise reply. I copy the suggestion, make any needed adjustments, and send it. This habit cuts my email response time by about 30 %.

## Tools I Rely On

- **LangChain** – orchestrates prompts and chains.
- **OpenAI GPT‑4** – provides the language model.
- **Python 3.11** – the programming language.
- **GitHub Actions** – automates daily updates.
- **Google Sheets** – stores client metadata.
- **WeasyPrint** – converts markdown to PDF.

## One Honest Limitation

The AI agent sometimes misinterprets vague client requests, producing proposals that miss key requirements. I must review every output manually, which adds a small amount of overhead and reduces the “hands‑off” feeling I hoped for.

## Trade‑Off Summary

The main trade‑off is the upfront time required to design robust prompts and test the agent. While this investment saves hours on each proposal, it initially cuts into billable work. Once the system is stable, the net gain in efficiency is clear.

By combining a reliable language model with disciplined prompt engineering, I have turned an AI agent into a steady assistant that handles the mechanical parts of freelancing while I focus on strategy and client relationships.

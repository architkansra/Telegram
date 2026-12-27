# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning raw language models into repeatable service workflows. Below is the exact process I follow, the tools I use, the numbers that keep the business sustainable, and the single limitation I accept as part of the trade‑off.

## Defining the Service Scope

1. **Identify the client problem** – I ask the client to describe the desired outcome in one sentence.  
2. **Map the workflow** – I break the outcome into discrete steps that an AI agent can execute, such as data extraction, content generation, and report formatting.  
3. **Set success criteria** – I define measurable checkpoints (e.g., word count, error rate) that the agent must meet before delivery.

## Building the Agent Stack

- **Framework**: I use **LangChain** to chain together prompts, memory, and external tools.  
- **Language Model**: The core is **OpenAI’s GPT‑4** (or an equivalent open‑source model hosted on **RunPod**).  
- **Data Retrieval**: For research‑type tasks I embed **LlamaIndex** to query a vector store built from public PDFs and my own notes.  
- **Automation**: I orchestrate repetitive actions with **Zapier** or **Make.com**, linking the agent’s output to Google Sheets, Notion, or Stripe for invoicing.  
- **Version Control**: All code and prompts live in a **GitHub** repository, with **Docker** containers that I spin up on demand via **GitHub Actions**.  
- **Monitoring**: I log each request in a **Google Sheet** that tracks request count, average latency, and error flags.

## Concrete Steps I Follow

1. **Create a prompt template** – I write a concise system message that tells the model its role (e.g., “You are a research assistant that extracts key figures from technical documents”).  
2. **Add memory** – I enable a short‑term memory buffer so the agent can retain context across multiple turns within a single client request.  
3. **Integrate tools** – I add a “search” tool that calls the **Perplexity API**, a “summarize” tool that uses a summarization model, and a “file‑format” tool that converts markdown to PDF via **Pandoc**.  
4. **Test locally** – I run the agent in a **Docker** container on my laptop, feeding it sample inputs and verifying that the output meets the success criteria.  
5. **Deploy to a serverless endpoint** – I push the container to **Render** or **Fly.io**, exposing a REST endpoint that I can call from Zapier.  
6. **Set up client onboarding** – I create a short questionnaire in **Typeform**, store the responses in **Airtable**, and trigger the agent via a Zap that passes the questionnaire data as parameters.  
7. **Deliver and invoice** – After the agent finishes, I review the final artifact, add any manual polish, and send an invoice through **Stripe** automatically.

## Numbers That Matter

- **Average project duration**: 4–6 client interactions (each interaction lasts roughly 30 minutes of agent time).  
- **Hourly rate**: $85 per hour of client‑facing work, which translates to $250–$350 per full project.  
- **Monthly earnings**: I consistently handle 12–15 projects, yielding $3,000–$5,250 in revenue.  
- **Tool costs**: OpenAI API usage averages $0.02 per 1,000 tokens; a typical project consumes 500

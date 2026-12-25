# Freelancing with AI agents

# Freelancing with AI Agents

I started offering AI‑driven services after discovering how quickly a well‑crafted agent can handle repetitive client work. My first contract was for a small e‑commerce store that needed product descriptions generated from supplier CSV files. I charged $120 per hour and delivered the initial batch of 200 descriptions in 5 hours, netting $600 after API costs.

## Define a concrete service

I focus on tasks that are rule‑based and data‑heavy:  
- PDF to Markdown conversion for legal firms.  
- Lead extraction from LinkedIn profiles and enrichment with company data.  
- Automated email drafting for sales teams using template variables.

Each service has a clear input‑output contract, which makes pricing transparent and reduces scope creep.

## Choose the right tool stack

I built my workflow with the following components:  

- **Python 3.11** as the language.  
- **LangChain** for chaining prompts, memory, and external tools.  
- **OpenAI GPT‑4** via the API (cost $0.02 per 1,000 tokens).  
- **Pandas** for data manipulation and **FastAPI** to expose a lightweight HTTP endpoint for clients.

I keep the code in a GitHub repository, use a virtual environment, and store secrets in a `.env` file. This setup costs virtually nothing beyond the API usage.

## Build the agent step by step

1. **Prompt engineering** – I write a concise system prompt that tells the model to read the input file, extract the required fields, and output JSON. I test the prompt with a few sample inputs and iterate until the output is consistent.  
2. **Chain construction** – I use a `SequentialChain` that first calls a PDF parsing tool (PyPDF2) and then passes the extracted text to the LLM.  
3. **Error handling** – I wrap the LLM call in a try/except block and fall back to a simple regex script if the model fails to produce the expected JSON schema.  
4. **API wrapper** – I expose the agent through FastAPI, allowing clients to POST a file and receive the processed JSON in seconds.

## Pricing and time management

I bill per project rather than per hour to simplify invoicing. A typical PDF‑to‑Markdown job takes about 3 hours of my time (including prompt tweaking and client review). I price these jobs at $360, which covers my hourly rate and leaves a $100 margin after the API cost (≈ $6 for 300,000 tokens).  

I allocate 8 hours per week to client work, which translates to roughly 2–3 projects. This schedule lets me maintain a steady income while keeping other freelance commitments.

## Workflow and client communication

- **Kick‑off call** – I ask the client to describe the desired output format and any edge cases.  
- **Prototype** – I deliver a small sample (e.g., 5 rows) within 24 hours to confirm that the agent meets expectations.  
- **Full delivery** – After approval, I run the agent on the complete dataset and send the final files.  
- **Review** – I ask the client to flag any inconsistencies; I manually correct them before the final invoice.

## One honest limitation

The biggest trade‑off is the need for manual quality control. AI agents can produce plausible‑looking errors — missing fields, incorrect formatting, or off‑topic content. In my experience, about 10 % of the output requires re‑work, which eats into profit and adds to the client’s review time. To mitigate this, I build a lightweight validation

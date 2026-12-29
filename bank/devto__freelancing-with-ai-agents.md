# Freelancing with AI agents

# Freelancing with AI Agents

## Introduction  

I began freelancing with AI agents by building a repeatable workflow that lets me deliver client‑ready work without spending hours on manual drafting. The system I use is fully automated, yet it still requires my oversight to ensure quality and alignment with client expectations.

## Setting Up the Agent  

1. **Environment** – I run a Python virtual environment inside Docker, installing `langchain`, `openai`, and `requests`. This isolates dependencies and makes the setup portable across machines.  
2. **API Access** – I keep my OpenAI API key in a `.env` file and load it with `python-dotenv`. For projects that need image generation, I also enable access to the DALL·E endpoint.  
3. **Prompt Architecture** – I create a master prompt that instructs the agent on tone, structure, and formatting. Inside this master prompt, I embed smaller, reusable sub‑prompts for specific tasks such as “summarize a 1,000‑word article in 150 words” or “generate a 5‑point list of marketing angles for a SaaS product.”  
4. **Testing** – Before taking any client work, I run a series of 10 test cases with known inputs and compare the outputs against a reference sheet stored in Notion. This step catches glaring hallucinations early.

## Client Workflow  

1. **Intake** – I use a Google Form that feeds into Zapier. When a client submits a brief, Zapier creates a Trello card in a “To‑Do” list and sends me a Slack notification.  
2. **Scope Definition** – In the Trello card, I add a checklist that includes deliverable format, deadline (expressed as a number of days), and price tier. I quote a flat fee of $200 for a 1,000‑word blog post and $150 for a 500‑word product description.  
3. **Execution** – I trigger the AI agent via a custom script that reads the Trello card description, pulls the relevant sub‑prompt, and runs the LangChain chain. The script logs the request ID and response to an Airtable base for auditability.  
4. **Review** – After the agent returns the draft, I run a quick sanity check: word count (verified with a Python script), readability score (using the `textstat` library), and a keyword compliance list. If the output meets all criteria, I push it to the client’s GitHub repository; otherwise I iterate on the prompt and re‑run.  
5. **Delivery** – Final files are exported as PDFs or Markdown, depending on the client’s preference, and a summary email is sent through Gmail using a templated script.

## Tools I Rely On  

- **LangChain** – orchestrates prompt chains and API calls.  
- **OpenAI API (GPT‑4)** – generates text and reasoning.  
- **DALL·E** – creates custom illustrations on demand.  
- **Zapier** – automates the transition from form submission to task creation.  
- **Trello** – visual board for tracking stages: “Brief Received,” “In Production,” “Review,” “Delivered.”  
- **Notion** – houses reference sheets, pricing tables, and client communication logs.  
- **Airtable** – logs each request ID, prompt version, and output metrics for future analysis.  
- **GitHub** – stores versioned deliverables and enables client access.  

## Pricing Model  

I price per deliverable rather than per hour to keep quotes transparent. Typical rates are:

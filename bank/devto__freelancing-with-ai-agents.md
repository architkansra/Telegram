# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents that handle repetitive client work, from data extraction to draft generation. The core of my setup runs on a 16 GB RAM laptop with a GTX 1660 GPU, using Python 3.11, Docker 20.10, and the LangChain framework version 0.0.312. I connect to OpenAI’s GPT‑4 model via the API, specifying a 2000‑token context window for each request, and I store reusable prompt templates in a Notion database that I query with the official Notion API.

To start a new client project I follow these concrete steps:  

1. **Define the scope** – I write a one‑page brief that lists the exact tasks the agent must perform, such as “extract invoicing data from PDFs” or “draft weekly status summaries.”  
2. **Create the agent skeleton** – I instantiate a LangChain `Agent` using the `OpenAI` LLM, set the `temperature` to 0.2 for deterministic output, and wrap the LLM call in a custom `Tool` that calls a FastAPI endpoint I built with Docker.  
3. **Integrate client tools** – For a marketing client I connect the agent to their Notion workspace, allowing it to read and update a shared content calendar via the Notion API. For a finance client I expose a Google Sheets connector through a Zapier webhook, enabling the agent to append calculated metrics directly to their sheet.  
4. **Test and iterate** – I run a sandbox environment with 10 sample inputs, measure token usage (averaging 350 tokens per request), and adjust the prompt engineering until the success rate climbs above 85 % on automated validation scripts.  

My pricing model is hourly, typically $75 per hour, and I have observed that agents I have deployed have reduced client onboarding time by roughly 40 % and have handled an average of 150 client requests per month without additional manual labor. In one recent engagement I processed 2,400 invoice entries in a single week, cutting the client’s manual review effort from 30 hours to under 5 hours.

The main limitation I have encountered is the need for high‑quality prompt design; even with a powerful model, ambiguous instructions lead to inconsistent outputs, requiring me to spend additional time reviewing and correcting the agent’s work. This trade‑off between rapid deployment and meticulous prompt craftsmanship shapes how I allocate effort across each project.

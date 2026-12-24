# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice where autonomous AI agents handle content creation, data extraction, and code assistance for clients. The work flows through a repeatable process that I share here so you can replicate it whenever you need.

## My tool stack
- **Compute**: a Linux VM (DigitalOcean droplet) running Python 3.11.  
- **Language model**: OpenAI GPT‑4 via the API.  
- **Orchestration**: LangChain to chain prompts, memory, and tool calls.  
- **Memory**: Pinecone vector store for client‑specific documents.  
- **Client briefs**: a Notion page linked to a Google Form for initial scope gathering.  
- **Invoicing**: Stripe checkout integrated with a simple Python script.

## Pricing model
I charge $55 per hour or a flat $200 for a standard deliverable (e.g., a 1500‑word article). Most projects fall in the 6–8 hour range, giving a revenue of $330–$440 per job.

## Step‑by‑step workflow
1. **Clarify scope** – Send a short Google Form link; the client fills in purpose, word count, tone, and any reference material.  
2. **Prompt template** – Write a structured prompt that includes role instructions, context summary, and exact output format. Example:  
   ```
   You are a professional copywriter. Write a 1500‑word article about [topic] for a B2B audience. Use a conversational tone, include two statistics, and end with a call‑to‑action. Output only the article text.
   ```  
3. **Build the agent** – In LangChain, attach the Pinecone store to retrieve relevant excerpts, set temperature to 0.2 for consistency, and wrap the GPT‑4 call in a chain.  
4. **Test and iterate** – Run a sandbox request, check token usage (average 800 tokens per request) and cost (≈$0.03 per 1,000 tokens). Adjust the prompt or temperature until the output meets quality standards.  
5. **Execute** – Fire the final request, capture the response, and paste it into a Notion page. Perform a quick manual read‑through (usually 5–10 minutes) to catch any glaring issues.  
6. **Deliver and invoice** – Export the Notion page as PDF, send to the client, and trigger the Stripe invoice script.

## Numbers that matter
- **Average token consumption**: 800 tokens → $0.024 in API fees.  
- **Time per project**: 6–8 hours of active work (including prompt tweaking).  
- **Profit margin**: After API costs and a 30‑minute manual edit, net profit per $200 job is roughly $150.

## Honest limitation
The agent can miss subtle tone nuances or industry‑specific jargon, which means I must spend additional time manually editing the output. That extra 30–40% of the original work reduces the effective profit margin, so I factor the edit time into my pricing.

By following this repeatable structure, I can take on multiple clients without reinventing the wheel each time, and the system remains functional long after any single model version is superseded.

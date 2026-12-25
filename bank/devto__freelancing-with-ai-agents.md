# Freelancing with AI agents

## Freelancing with AI Agents

I run a solo freelance practice that delivers AI‑driven solutions for small businesses. My hourly rate is $45, and I typically handle five active projects at a time.  

**Tool stack**  
- **LangChain** for chaining prompts, memory, and external APIs.  
- **OpenAI GPT‑4** for text generation, costing about $0.02 per 1,000 tokens.  
- **Anthropic Claude** for concise summarization, billed at $0.03 per 1,000 tokens.  
- **Llama 3** (self‑hosted) via Docker, using a single GPU to keep inference costs under $5 per month.  
- **Pinecone** vector store for semantic search, $0.10 per 1,000 embeddings.  
- **Zapier** to connect client intake forms (Google Forms) to project management boards (Airtable).  
- **GitHub Actions** for automated testing of custom agents before delivery.  
- **VS Code** with the Copilot extension for prompt iteration.  

**Workflow steps**  
1. **Client brief** – I capture requirements in an Airtable record; Zapier creates a new GitHub issue that triggers a GitHub Action workflow.  
2. **Prompt design** – I spend roughly 20 minutes per client drafting a base prompt, then run A/B tests using the LangChain `PromptTemplate` to compare outputs.  
3. **Agent construction** – I build a simple “task‑oriented” agent that calls the OpenAI API for drafting, the Claude API for polishing, and the Llama 3 model for domain‑specific reasoning (e.g., financial calculations).  
4. **Data integration** – For projects needing up‑to‑date information, I index the client’s public data (PDFs, CSVs) in Pinecone, enabling the agent to retrieve relevant context without manual copy‑pasting.  
5. **Testing** – GitHub Actions execute a suite of unit tests that verify the agent’s response format, latency (target < 1 second per call), and error handling.  
6. **Delivery** – The final artifact is a Docker container that the client can run locally or on a cheap VPS; I provide a one‑page README that lists required environment variables and a command to start the service.  

**Pricing model**  
- **Base fee** – $45 per hour for setup and customization.  
- **Usage fee** – 10 % of API consumption (e.g., $2 for 1 M token usage).  
- **Maintenance retainer** – $200 per month for up to 10 hours of fine‑tuning and bug fixes.  

**Concrete example**  
A recent client needed an automated email newsletter generator. I built an agent that:  
- Pulled the latest blog posts from a Supabase table (50 records).  
- Generated a 300‑word summary with Claude (≈ $0.015).  
- Drafted a personalized email using GPT‑4 (≈ $0.006).  
- Sent the final email via Zapier to Mailchimp (no extra cost).  
Total billable time: 3 hours (setup) + 1 hour (testing) = 4 hours → $180. API cost ≈ $0.02.  

**Limitation / trade‑off**  
The biggest trade‑off is the upfront time required to design reliable pipelines; a new client may wait

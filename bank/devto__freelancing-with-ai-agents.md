# Freelancing with AI agents

# Freelancing with AI Agents

When I first started offering AI‑driven services, I quickly realized that the core of my work is still the same: understanding the client’s problem, designing a solution, and delivering value. The difference is that I now let an autonomous agent handle repetitive parts of the workflow while I focus on strategy and quality control.

## Choosing a narrow use case  
I specialize in automating data extraction from PDFs and web pages for small businesses. The scope is limited enough to keep the agent’s prompts simple, yet broad enough to justify a premium rate.

## Building the agent  
1. **Framework** – I use LangChain (Python 3.11) to chain together prompt templates, external tools, and memory.  
2. **Model** – The primary LLM is OpenAI’s GPT‑4 API; I also experiment with Claude for cost‑sensitive jobs.  
3. **Tools** – For PDF parsing I call the `pymupdf` library; for web scraping I integrate Apify’s actor endpoints.  
4. **Prompt design** – I write a system prompt that defines the agent’s role (“You are a reliable data extraction assistant”) and a task prompt that describes the exact format of the output (e.g., JSON array of key‑value pairs).  
5. **Testing** – I run a sandbox dataset of 200 documents, record success rates, and adjust the temperature setting (0.2 for deterministic output).  

## Pricing and workflow  
I bill $80 per billable hour. A typical project consists of:  

- 4 hours to configure the agent and run initial tests  
- 6 hours of execution (the agent processes the files)  
- 2 hours of client review and revisions  

That adds up to 12 hours, which translates to $960 per engagement. Because the agent can work continuously while I sleep, my effective hourly productivity is higher than a traditional manual process, where I would need to spend 20 hours on the same volume of work.

## Tools and metrics I track  
- **LangChain** for pipeline orchestration  
- **OpenAI GPT‑4** (cost ≈ $0.03 per 1,000 tokens)  
- **PostgreSQL** for logging each request and its outcome  
- **GitHub Actions** for automated testing of the pipeline  

I monitor three key metrics: success rate (target > 95 %), average turnaround time (goal < 24 hours), and net profit after API costs (aim for > $800 per job).

## Honest limitation  
The biggest trade‑off is the need for manual verification. Even with a low temperature setting, the agent occasionally hallucinates field names or extracts incorrect values, requiring me to spend roughly 15 % of the total hours double‑checking the output. This verification step reduces my billable efficiency but is essential to maintain client trust.

## Final thoughts  
Freelancing with AI agents lets me deliver faster, more consistent results while keeping my service differentiated through human oversight. By tightly scoping the work, selecting a reliable framework, and pricing the engagement around clear, measurable deliverables, I can sustain a profitable practice without relying on fleeting market trends.

# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing after mastering the art of prompting large language models. The core of my workflow revolves around three tools: the OpenAI GPT‑4 API, LangChain for chaining prompts, and Notion for tracking tasks and invoices.

**Step 1 – Define the deliverable**  
I ask the client for a clear, measurable outcome, such as “write a 1,500‑word blog post on renewable energy” or “build a REST API endpoint that returns JSON data.” This concrete target lets me break the work into bite‑size pieces.

**Step 2 – Chunk the work**  
Using LangChain, I create a chain that handles each sub‑task: research summary, outline generation, draft writing, fact‑checking, and final polishing. Each chain receives a prompt that specifies tone, style, and required keywords.

**Step 3 – Run the prompts**  
I send the prompts to the GPT‑4 API with a token budget of 2,000 per request. For a typical blog post, the chain consumes about 1,800 tokens, leaving room for revisions. I keep a spreadsheet in Notion that logs the token count and cost per request (currently $0.02 per 1,000 tokens).

**Step 4 – Review and edit**  
The AI output is rarely perfect. I spend roughly 20 % of the total project time polishing the text, fixing factual errors, and ensuring the voice matches the client’s brand. In practice, a 5‑hour project often requires 1 hour of human editing.

**Step 5 – Package and invoice**  
I export the final files, update the Notion board, and send an invoice. My rate is $50 per hour, and because the AI handles research and first drafts, I can deliver the same quality in about 4 hours of my time instead of 6 hours without AI assistance.

**Concrete numbers**  
- Average project size: 1,500–3,000 words or a set of API endpoints.  
- Time saved per project: 1–2 hours of research and drafting.  
- Cost per token: $0.02, translating to roughly $3–$6 per project for the API calls.  
- Hourly rate: $50, yielding a net profit margin of about 30 % after API expenses.

**One honest limitation**  
The trade‑off is the reliance on API usage fees. When a project demands extensive fact‑checking or highly technical content, the number of requests climbs, inflating costs and squeezing my margin. To mitigate this, I cap the number of API calls per project and allocate extra time for manual verification, which reduces overall efficiency but preserves profitability.

# Freelancing with AI agents

# Freelancing with AI Agents: A Hands‑On Guide  

I started freelancing with AI agents after realizing that repetitive writing and data‑processing tasks could be automated without sacrificing quality. Below is the exact workflow I use, the tools that keep everything running, and the single trade‑off I’ve learned to live with.

## 1. Choose the Right Agent for the Job  

- **Task definition** – I break every project into a clear outcome (e.g., “write a 1,500‑word SEO article” or “generate a CSV report from a Google Sheet”).  
- **Model selection** – For text generation I rely on GPT‑4 via the OpenAI API. For structured data extraction I use the same model with a prompt that forces JSON output, or I switch to Claude‑3 for lower‑cost summarization.  
- **Cost check** – GPT‑4 costs roughly $0.02 per 1,000 tokens. A 1,500‑word article averages 1,800 tokens, so the API fee is about $0.04 per piece. I factor this into my pricing from day one.  

## 2. Build a Reliable Workflow  

1. **Prompt template** – I keep a reusable prompt in a Notion page, inserting placeholders for client‑specific data (keyword, tone, word count).  
2. **LangChain integration** – My Python script imports LangChain, loads the OpenAI API key from environment variables, and chains the prompt with a “verification” step that calls a second model to flag factual inconsistencies.  
3. **Automation** – I connect the script to a Make (formerly Integromat) scenario: when a new Trello card moves to “In Progress,” the scenario pulls the brief, runs the script, and posts the draft back to the card.  
4. **Version control** – All prompts and scripts live in a private GitHub repo. Each change is tagged, so I can roll back if a prompt drift occurs.  

## 3. Pricing and Client Management  

- **Base rate** – I charge $300 for a standard SEO article (≈1,500 words).  
- **Cost recovery** – Subtracting the $0.04 API fee and allocating 15 % of my time for review, my net profit per article is roughly $260.  
- **Client communication** – I always state the expected delivery window in days, not hours, and I include a short “quality assurance” note: “All facts will be double‑checked by a secondary model before final delivery.”  

## 4. Real‑World Example  

A client asked for a list of 20 marketing trends. I:  

1. Prompted the agent to output a JSON array of objects, each with “title” and “summary.”  
2. Ran the output through a validation script that checks each summary against a curated list of reputable sources (using a local Llama‑2 model).  
3. Delivered the cleaned list in a Google Docs file, which the client approved without revisions.  

The total time from brief to delivery was 4 hours, and the API cost was $0.03, giving me a comfortable margin.

## 5. The Trade‑Off You Must Accept  

The biggest limitation I’ve encountered is **hallucination**. Even with a verification step, the primary model can fabricate statistics or misinterpret nuanced prompts. To mitigate this, I run a secondary check, which adds roughly 15 % to my delivery time and increases my workload. I’ve learned to price this extra effort into every quote, because skipping it would risk client trust.

---

By following these concrete steps — selecting the appropriate model, building a repeatable prompt‑driven pipeline, pricing with API costs in mind, and acknowledging the hallucination trade‑off — you can freelance confidently with AI agents, no matter when you read this guide.

# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have built a freelance practice around AI agents, and I want to share the exact workflow that lets me deliver client projects reliably without relying on human assistants.

## Defining the Service

I offer a “AI‑driven research and writing” service. Clients give me a brief, and I produce a polished report or article in a few hours. My rate is $75 per hour, and I typically spend 8–10 hours on a standard project, netting $600–$750 per engagement.

## Choosing the Toolset

- **Programming language:** Python 3.11  
- **AI model access:** OpenAI GPT‑4 API (pay‑per‑token)  
- **Orchestration framework:** LangChain 0.0.312  
- **Prompt management:** Custom YAML files stored in a Git repository  
- **Testing environment:** Docker container with a SQLite database for storing prompt versions  

I keep the stack lightweight so that the cost per request stays predictable. A typical request costs about $0.02 in API fees, and I limit the number of calls to under 150 per project.

## Building the Agent

1. **Scope the task** – I write a one‑sentence description of the deliverable, e.g., “Summarize the latest market trends for renewable energy in Europe.”  
2. **Select the model** – I lock the model version to GPT‑4‑preview to avoid unexpected upgrades.  
3. **Create the prompt template** – I use a YAML file with placeholders for context and output format. Example snippet:

   ```yaml
   system: You are a research assistant.
   user: {{query}}
   output_format: markdown with headings and bullet points.
   ```

4. **Chain the steps** – I chain three agents:  
   - *Retriever* (uses FAISS vector store to fetch relevant snippets)  
   - *Synthesizer* (calls GPT‑4 to combine retrieved material)  
   - *Editor* (calls GPT‑4 again to polish language and verify word count)  

5. **Test iteratively** – I run the chain on 20 sample queries, record latency (average 1.8 seconds) and token usage (average 250 tokens). I adjust the retriever’s similarity threshold until the success rate climbs above 92 %.

6. **Deploy** – The Docker image is pushed to a private registry, and I spin up a small EC2 instance that exposes a REST endpoint. Clients can trigger the agent via a simple curl command or through a Zapier webhook.

## Pricing the Work

I calculate my price by estimating the total token count and the expected runtime. For a 5 000‑word report, I anticipate 7 500 tokens, which at $0.02 per token equals $150 in API costs. Adding my time (8 hours × $75) gives $600, and I add a 20 % buffer for unexpected token usage, arriving at a final quote of $720.

## Honest Limitation

The biggest trade‑off is the reliance on API latency. If the provider experiences a slowdown, the total project time can increase by 30 % or more, forcing me to either absorb the extra cost or renegotiate the deadline with the client. I mitigate this by caching frequent query results and by setting a maximum token budget per step, but occasional delays remain an inherent risk.

## Real‑World Example

A client asked for a 3 000‑word market analysis

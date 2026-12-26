# AI agent workflows

# AI Agent Workflows

In my practice I build pipelines where multiple AI agents cooperate to solve a problem end‑to‑end. The design is deliberately modular, so each piece can be swapped or scaled without rewriting the whole system.

**Step 1 – Define the agents and their responsibilities**  
I create three distinct agents:  

1. **Extraction agent** – a Python script that calls the OpenAI completion endpoint to pull structured data from raw text. It processes roughly 2,000 tokens per minute and costs about $0.03 per 1,000 tokens.  
2. **Analysis agent** – a lightweight Node.js function that consumes the extraction output, runs a sentiment‑analysis model, and adds metadata. It adds less than 100 ms of latency per request.  
3. **Publication agent** – a Go service that formats the final result into a JSON payload and pushes it to a webhook endpoint.

**Step 2 – Chain the agents together**  
Using LangChain’s `SequentialChain`, I link the three agents so the output of the extraction agent feeds directly into the analysis agent, and its output feeds the publication agent. The chain is defined once and then instantiated for each incoming request, ensuring deterministic flow.

**Step 3 – Manage state with a persistent store**  
I persist intermediate results in Redis, setting a TTL of 24 hours. This reduces repeated calls to the extraction agent by about 70 % and allows the system to recover from transient failures without re‑processing the same input.

**Step 4 – Orchestrate execution**  
The workflow is triggered by a webhook from an upstream system. A lightweight cron‑style script checks the queue every 5 minutes, pulls up to 150 pending jobs, and launches the chain in parallel using Python’s `concurrent.futures`. The whole pipeline typically completes within 2 seconds per job.

**Step 5 – Monitor, log, and iterate**  
I instrument each agent with Prometheus metrics: request count, latency, and error rate. A Grafana dashboard displays real‑time health, and alerts fire if the error rate exceeds 2 % or latency surpasses 3 seconds. When a new requirement emerges, I add or replace an agent without disrupting the existing chain.

**Concrete tools and numbers**  
- Python 3.11, Node.js 18, Go 1.22  
- OpenAI API (completion model), Hugging Face sentiment model  
- Redis 7 (TTL = 24 h)  
- LangChain 0.2.1, Prometheus 2.45, Grafana 10  
- Average cost per full run: $0.045  
- Average processing time per request: 1.8 seconds  

**Limitation / trade‑off**  
The main trade‑off is cost versus latency: scaling the pipeline to handle higher throughput drives up API usage fees, and the cheapest latency‑optimized configuration sometimes sacrifices the depth of analysis performed by the analysis agent. Balancing these factors requires continuous monitoring and occasional re‑weighting of resources.

# AI agent workflows

# AI Agent Workflows  

I design AI agent workflows that automate repetitive tasks across multiple services. The core of my system consists of four concrete layers: trigger, planner, executor, and monitor.  

**Trigger** – I start with a webhook endpoint hosted on a lightweight Docker container. When a user submits a form on my site, the webhook fires in under 150 ms and pushes the payload to a message queue (RabbitMQ).  

**Planner** – The payload is handed to a Python script that uses LangChain to break the request into a sequence of actions. I define each step with a clear output schema, which keeps the plan deterministic. Typical plans contain 3‑5 steps and require about 10 minutes to configure for a new use case.  

**Executor** – Each step runs in an isolated Docker container. I use requests for HTTP calls, SQLite for local state, and a small Llama‑2 model hosted on a GPU instance for classification tasks. A single execution cycle, from trigger to final result, averages 200 ms for simple lookups and 1.2 s for data‑intensive transformations.  

**Monitor** – After execution, a Prometheus exporter records success rates, latency, and error counts. I set alerts for failure rates above 2 % or latency exceeding 2 seconds. The dashboard updates in real time, and I can drill down to the exact container log with a single click.  

### Concrete Example  

A client wants to collect product prices from three e‑commerce sites. My workflow:  

1. **Trigger** – User clicks “Start scrape” on a dashboard; the click creates a JSON payload with the product URLs.  
2. **Planner** – LangChain generates a plan: (a) fetch page HTML, (b) parse price with a CSS selector, (c) store result in SQLite, (d) send summary email via SendGrid.  
3. **Executor** – Four Docker containers run the steps sequentially. Each fetch takes ~300 ms, parsing ~50 ms, storage ~20 ms, email ~150 ms. Total runtime ~1.2 s.  
4. **Monitor** – Prometheus shows 99.5 % success, 0.8 % timeout rate, and average latency 1.1 s.  

### Tools & Numbers  

- **Message queue:** RabbitMQ (throughput 10 k msgs/min)  
- **Orchestration:** Docker Compose (3 services)  
- **Language:** Python 3.11, 200 lines of code for the planner  
- **Storage:** SQLite (max 5 GB)  
- **Compute:** 2 vCPU, 8 GB RAM GPU instance (cost ≈ $0.45 per hour)  

### Honest Limitation  

The biggest trade‑off is cost versus flexibility. Running multiple external API calls in each executor step can quickly increase the monthly bill, especially when the price‑scraping job scales to 10 000 requests. To keep expenses low, I sometimes batch calls or cache results, but this reduces the real‑time freshness of the data. Balancing low latency with predictable cost is the primary constraint I manage daily.

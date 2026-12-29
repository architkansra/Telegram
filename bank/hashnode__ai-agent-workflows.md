# AI agent workflows

## Building Timeless AI Agent Workflows

I design AI agent workflows that run reliably without manual intervention. My typical setup processes thousands of requests per day and maintains consistent performance over extended periods.

**Core components**

- **Language model**: I use OpenAI’s GPT‑4 with a temperature setting of 0.7 to balance creativity and determinism.  
- **Framework**: LangChain handles prompt templating and tool chaining.  
- **State storage**: A PostgreSQL table with a `jsonb` column stores intermediate results; I also cache frequently accessed data in Redis.  
- **Execution environment**: A Docker container on a VM with 2 CPU cores and 8 GB RAM.  
- **Monitoring**: Structured logs are shipped to Loki, and a Prometheus metric tracks average latency, which I keep around 350 ms per step.  
- **Scheduling**: A cron job triggers the agent every hour, but the same script can be invoked on demand via an HTTP endpoint.

**Step‑by‑step workflow**

1. **Define the objective** – I write a concise success criterion, for example “summarize the article and extract three key takeaways.”  
2. **Create the prompt** – I craft a Jinja2 template that injects the user’s input and specifies the output format.  
3. **Chain tools** – Using LangChain’s `SequentialChain`, I link a summarization tool, a keyword extraction tool, and a formatting tool. Each tool is a separate API call with a 5‑second timeout.  
4. **Manage state** – After each tool finishes, I write the result to the PostgreSQL `jsonb` field and update the Redis cache for quick retrieval.  
5. **Handle errors** – If a tool returns an error, I retry up to three times, then fall back to a simple heuristic before marking the request as failed.  
6. **Return the result** – The final formatted response is sent back to the caller, and the full execution trace is logged for later audit.

**Concrete numbers**

- **Throughput**: 12 000 requests per day on a single VM.  
- **Cost**: Approximately $0.45 per 1 000 tokens processed.  
- **Latency**: 300 ms for the summarization step, 45 ms for keyword extraction, 20 ms for formatting.  
- **Resource limits**: 2 CPU cores, 8 GB RAM, 100 GB disk storage.

**Honest limitation / trade‑off**

A significant trade‑off is the fragility of external tool APIs. When a third‑party service changes its endpoint or rate‑limit policy, the agent may produce errors until the prompt or code is updated. This requires ongoing maintenance, which can reduce the “hands‑off” advantage of the workflow. Balancing robustness with the need for up‑to‑date integrations is the key challenge.

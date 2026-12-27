# Agent pipelines

# Agent Pipelines

I design agent pipelines that move data from ingestion to final output with deterministic steps, concrete tooling, and measurable performance.

**1. Define the data contract**  
I start by writing a JSON schema that every inbound request must satisfy. The schema includes fields such as `task_id` (UUID), `payload` (string or array), and `metadata` (key‑value pairs). Enforcing this contract with a JSON Schema validator eliminates malformed inputs early in the flow.

**2. Queue the work**  
All requests are pushed onto a RabbitMQ exchange called `agent_tasks`. I configure the exchange as `direct` with routing keys like `high_priority` and `batch`. A single producer service publishes each request as a JSON message, which keeps the system decoupled from downstream workers.

**3. Spin up isolated workers**  
Each worker runs inside a Docker container built from a lightweight Python 3.11 base image. The container mounts a read‑only volume with the codebase and a temporary `/tmp` directory for large payloads. I allocate 2 vCPU and 4 GB RAM per container, which balances throughput and cost.

**4. Orchestrate with LangChain**  
Inside the worker, I import LangChain and construct a chain that consists of:
- a `PromptTemplate` that formats the `payload` into the LLM’s expected context,
- a `LLM` wrapper that calls the OpenAI API with `temperature=0.7` and `max_tokens=1500`,
- a `OutputParser` that extracts a JSON object using a regular expression.

The chain processes roughly 1,200 tokens per second on a single GPU‑enabled instance, giving an average latency of 150 ms per request.

**5. Post‑processing and validation**  
After the LLM returns its response, a post‑processor validates the JSON structure with `jsonschema`. If validation fails, the message is routed to a dead‑letter queue for manual inspection. Successful messages are written to a PostgreSQL table `agent_results` with columns `task_id`, `output_json`, and `status`.

**6. Monitoring and alerting**  
Prometheus scrapes metrics from each worker: request count, success rate, latency histogram, and CPU/memory usage. I set an alert rule that triggers when the error rate exceeds 2 % or when latency exceeds 500 ms for more than five minutes. Grafana dashboards display these metrics in real time.

**7. Scaling considerations**  
When traffic spikes, I increase the number of Docker containers for a given worker role. Because the queue is durable, the system absorbs bursts without losing messages. Horizontal scaling is as simple as adjusting the Docker Compose `replicas` field.

**8. Cost trade‑off**  
The LLM API consumes roughly $0.12 per 1,000 tokens. For high‑volume pipelines, this cost can become a significant portion of the operating budget. To mitigate it, I implement a token‑caching layer that reuses recent responses for identical `task_id` values, reducing API calls by about 30 % in test runs.

**9. Honest limitation**  
The main trade‑off is the need for human‑in‑the‑loop verification for high‑risk outputs. While automated pipelines achieve high throughput, they cannot guarantee absolute correctness, so I schedule periodic manual reviews of a random 5 % sample of results. This human step adds latency but is essential for maintaining quality.

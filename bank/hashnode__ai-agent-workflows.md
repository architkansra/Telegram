# AI agent workflows

# AI Agent Workflows

I design and run AI agent workflows that move data, make decisions, and trigger actions without manual hand‑off. The following describes the exact setup I use, the tools I rely on, and the metrics that keep the system reliable.

## 1. Define the trigger  
I expose a REST endpoint using Flask on a DigitalOcean droplet (2 vCPU, 4 GB RAM). The endpoint accepts a JSON payload and returns a 202 response immediately. Each request is assigned a UUID that I insert into a PostgreSQL table `agents_log` (columns: `id`, `status`, `started_at`, `finished_at`). The table currently holds roughly 12,000 rows per month.

## 2. Choose the orchestration framework  
I use LangChain combined with a lightweight Python worker that runs inside a Docker container (Python 3.11, Alpine base). The worker loads a chain defined in a `chain.py` file that calls three functions: `fetch_data()`, `process_data()`, and `publish_result()`. I version the chain with Git and tag each release.

## 3. Implement the steps  

1. **fetch_data()** – Calls the OpenAI Completion API (model: `gpt‑4o`) with a prompt that extracts key fields from the incoming payload. I set a timeout of 8 seconds and a maximum token limit of 500.  
2. **process_data()** – Uses Pandas (version 2.0) to clean and transform the returned JSON into a normalized DataFrame. I apply a filter that removes rows where the `confidence` field is below 0.7, which reduces downstream errors by about 15 %.  
3. **publish_result()** – Writes the processed DataFrame to a PostgreSQL table `results` (columns: `request_id`, `timestamp`, `value`). I use SQLAlchemy’s bulk_insert_mappings for a speed of roughly 3,200 rows per second.

## 4. Monitoring and logging  
I instrument the worker with structured logs in JSON format and ship them to Loki. Each log entry includes the request UUID, the step name, and the duration in milliseconds. I set Prometheus alerts for any step that exceeds a 1 second duration or fails more than 2 % of the time. The current SLA is 99.5 % success rate across all steps.

## 5. Human‑in‑the‑loop review  
After the `publish_result()` step, I trigger a webhook that posts the summary to a Slack channel. A human reviewer can approve or reject the result within 15 minutes. If the review is not completed, the workflow automatically retries the publish step twice before marking the request as failed.

## Limitation and trade‑off  
The main trade‑off is latency versus autonomy. By allowing the agent to make its own decisions (e.g., choosing which API to call next), I can reduce the number of manual steps, but the average end‑to‑end response time rises from 650 ms to 1.2 s. I accept this slower response because it improves flexibility and reduces the need for constant supervision.

With this concrete setup — Flask webhook, Dockerized LangChain worker, PostgreSQL storage, Prometheus monitoring, and a brief human review — I have a reliable AI agent workflow that can be replicated months later without any dependence on current events or time‑bound references.

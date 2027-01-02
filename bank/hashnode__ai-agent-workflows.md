# AI agent workflows

## Building Reliable AI Agent Workflows  

I have built a stable AI agent pipeline that handles data extraction, decision making, and notification without manual oversight. The system runs continuously, processing each incoming request from start to finish in under a second.

### 1. Define the trigger  
I expose a single HTTP endpoint using **n8n**. The endpoint receives a JSON payload that contains the user’s raw request. No authentication is required for simplicity, but I recommend adding an API key in production.

### 2. Parse the input  
A lightweight Python script (Python 3.11) receives the payload via a webhook node. It uses regular expressions to extract the relevant fields — for example, the target URL and the query parameters. The script validates the structure and returns a clean dictionary.

### 3. Call the language model  
The parsed dictionary is sent to the **OpenAI** API. I configure the request with:
- `model`: `gpt‑4o-mini`
- `temperature`: `0.2`
- `max_tokens`: `500`
- `timeout`: `10` seconds  

The response is streamed back to the workflow, where I capture the full text for downstream processing.

### 4. Post‑process the output  
A second Python node extracts the actionable items from the LLM response. I use a combination of string slicing and a small **spaCy** model to identify tasks, deadlines, and URLs. The script writes the extracted entities into a **PostgreSQL** table called `agent_logs`.

### 5. Persist results  
Each run inserts a row into `agent_logs` with the following columns:
- `id` (serial primary key)  
- `request_id` (UUID)  
- `raw_input` (text)  
- `llm_response` (text)  
- `extracted_tasks` (jsonb)  
- `status` (`success` or `failed`)  
- `timestamp` (automatically set by the database)

The table holds up to 1 GB of data; I prune entries older than 30 days with a simple `DELETE` query to keep storage predictable.

### 6. Notify the user  
If the `status` is `success`, I trigger a **Slack** webhook that posts a concise summary: the original request, the identified tasks, and a link to the full log entry. For failures, the message includes the error code returned by the API.

### 7. Monitoring and scaling  
I run the n8n instance on a small **DigitalOcean** droplet with 2 CPU cores and 4 GB RAM. The system handles an average of 120 requests per day, with peaks of 300 during promotional periods. Resource usage is logged in **Prometheus**, and I set alerts for CPU > 80 % or response latency > 2 seconds.

### Honest limitation / trade‑off  
The primary trade‑off is cost versus latency. Extending the context window or raising the `max_tokens` parameter improves the quality of the LLM’s reasoning but increases the per‑request expense linearly. To keep expenses predictable, I cap the context size at 2 000 tokens, which occasionally results in truncated reasoning for very complex prompts. I accept this limitation because it balances budget constraints with reliable performance.

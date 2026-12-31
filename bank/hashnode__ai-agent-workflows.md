# AI agent workflows

# Building Reliable AI Agent Workflows

I run a self‑hosted AI agent that transforms raw CSV files into structured JSON records for downstream analytics. The pipeline is fully automated, stateless, and can be replicated on any server that supports Python and HTTP requests.

## Core Components
- **Python 3.11** for custom processing logic  
- **OpenAI GPT‑4** API for natural‑language decisions  
- **n8n** for visual workflow orchestration  
- **PostgreSQL** for persistent state and result storage  
- **cURL** and **Python requests** for external API calls  

## Step‑by‑Step Workflow
1. **Trigger**: n8n detects a new CSV file in the `incoming/` folder via a webhook.  
2. **Download**: A Python script fetches the file using `requests` and stores it locally.  
3. **Parse**: The script reads the CSV with `pandas`, converting each row into a dictionary.  
4. **Enrich**: For each dictionary, I call the OpenAI API with a prompt that asks for a classification and a confidence score. The request payload includes a maximum of 1,000 tokens to control cost.  
5. **Store**: Results are written to a PostgreSQL table `agent_results` with columns `id`, `row_key`, `classification`, `confidence`, `timestamp`.  
6. **Notify**: n8n posts a success message to a Slack channel using an incoming webhook.  

## Performance Metrics
- **Throughput**: Average of 300 rows processed per minute.  
- **Latency**: End‑to‑end time from file arrival to result persistence stays under 1.5 seconds.  
- **Cost**: Approximately 0.0005 USD per 1,000 tokens, keeping daily expenses around 3 USD for the typical load.  

## Honest Limitation
The main trade‑off is the balance between context length and cost; extending the prompt to include more background information improves accuracy but raises token usage, which directly impacts the budget. I mitigate this by limiting the context to the most relevant fields and by capping the number of rows processed per API call.

## Replication Tips
- Deploy n8n in a Docker container to ensure consistent environment across machines.  
- Use environment variables for API keys and database credentials; never hard‑code secrets.  
- Monitor the `agent_results` table with a simple Grafana dashboard to spot backlogs early.  

This workflow has proven robust over extended periods, delivering reliable output without manual intervention.

# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that runs continuously, handling data ingestion, decision making, and output generation without human intervention.  

## Purpose and Scope  
I defined the agent to process structured CSV files, extract key metrics, and generate concise summaries for downstream reporting. The scope is limited to a single file per run, which keeps the system predictable and easy to test.  

## Tool Selection  
I chose Python 3.11 as the runtime, LangChain for orchestration, and OpenAI’s GPT‑4 for language generation. All components are containerized with Docker 23.0, ensuring reproducible environments across machines.  

## Environment Setup  
I created a virtual environment using `python -m venv venv`, installed the required packages (`langchain`, `openai`, `pandas`, `faiss-cpu`), and built a Docker image with the following Dockerfile snippet:  

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "run_agent.py"]
```  

The container runs on a modest VM with 2 CPU cores and 4 GB RAM, which is sufficient for the workload.  

## Core Steps  

1. **Ingest Data** – I load the CSV into a pandas DataFrame and split it into chunks of 500 rows each.  
2. **Vectorize Content** – Using FAISS, I embed each chunk with the `text-embedding-ada-002` model and store the vectors in an index.  
3. **Prompt Design** – I craft a prompt that includes the question, a brief context from the vector store, and placeholders for tool calls. Example:  

   ```
   You are a data analyst. Based on the following context, answer the question: {context}
   Question: {question}
   ```  

4. **Tool Integration** – For calculations, I expose a simple Python function `def compute_total(df): return df['sales'].sum()` and register it with LangChain’s `Tool` class. The agent can invoke this function when the question demands arithmetic.  
5. **Execution Loop** – I run the agent in a loop that processes each chunk, retrieves relevant vectors, constructs the prompt, calls the LLM, and optionally triggers the tool. Each iteration completes in roughly 0.8 seconds on the test VM.  
6. **Persist Results** – After processing all chunks, I write a JSON summary file to `/output/summary.json` and also append a row to a SQLite database for historical tracking.  

## Monitoring and Logging  
I instrument the workflow with structured logs using Python’s `logging` module, writing JSON entries to `/logs/agent.log`. Metrics such as token usage (average 120 tokens per request) and latency are exported to Prometheus, enabling real‑time dashboards.  

## One Honest Limitation  
The primary trade‑off is cost versus latency: each LLM call consumes a non‑trivial number of tokens, and the per‑request expense can rise quickly when the agent processes large documents. To keep latency low, I limit the context window to 3 000 tokens, which sometimes forces me to truncate relevant information, reducing answer quality in edge cases.  

## Deployment and Scaling  
I deploy the Docker image on a Kubernetes cluster using a Deployment manifest that requests 1 CPU and 2 GB memory per pod. Horizontal pod autoscaling is based on CPU utilization, allowing the system to scale up during peak ingestion periods.  

## Maintenance Practices  
I schedule a weekly health check that verifies the vector store

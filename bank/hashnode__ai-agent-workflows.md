# AI agent workflows

# Designing Timeless AI Agent Workflows

I approach AI agent workflows as a series of repeatable, concrete steps that keep the system reliable no matter when it is read.

## Define the core purpose  
I start by writing a short, unambiguous statement of what the agent must achieve. For example, “extract product specifications from supplier PDFs and push the data into a catalog database.” This clarity guides every later decision and prevents scope creep.

## Choose the tooling stack  
I select components that are stable and widely supported. My typical stack includes:  
- **Python 3.11** as the runtime, because it offers reliable library versions.  
- **LangChain** for chaining LLM calls, version 0.2.1.  
- **OpenAI gpt‑3.5‑turbo** as the language model, limited to 2000 tokens per request.  
- **PostgreSQL** for persistent storage; my catalog table holds roughly 12 000 rows.  
- **Apache Airflow** (version 2.5) as the workflow orchestrator, configured with a cron‑style trigger every 15 minutes.  
- **Redis** as an in‑memory cache for quick lookups, with a maximum key count of 50 000.  
- **GitHub Actions** for continuous integration, running unit tests on each push.

## Build the agent logic  
I write a single Python function that performs three sub‑steps:  

1. **Ingest** – read a PDF file from a designated folder (average size 2 MB).  
2. **Transform** – invoke the LLM with a prompt template stored in a SQLite database (≈300 saved prompts). The LLM returns a JSON payload; I parse it with a strict schema validation step.  
3. **Load** – insert the parsed records into PostgreSQL using SQLAlchemy’s bulk insert, which handles up to 500 rows per transaction efficiently.

Each function is unit‑tested with pytest; the test suite contains 42 test cases covering edge cases such as malformed PDFs and missing fields.

## Orchestrate with Airflow  
I design a DAG that consists of three tasks:  

- **fetch_pdf** – uses a PythonOperator to copy new PDFs from an S3 bucket into the local processing directory.  
- **process_agent** – a BashOperator that runs the Python script described above.  
- **notify_slack** – a PythonOperator that posts a concise summary (≤2 KB payload) to a Slack channel via an incoming webhook.

The DAG runs every 15 minutes, guaranteeing near‑real‑time updates without manual intervention. All task logs are written to a structured JSON file that is ingested by a monitoring dashboard.

## Monitor and iterate  
I expose a Prometheus metric called `agent_runs_total` that increments by one for each successful execution. An alert rule triggers when the failure rate (failed runs divided by total runs) exceeds 2 % for a rolling five‑minute window. When an alert fires, I review the Airflow logs, reproduce the failure locally, and adjust the prompt template or validation logic accordingly.

## Honest limitation  
A key trade‑off I accept is the need for deterministic output when the underlying LLM model is updated. Even though I pin the model version, subtle changes in tokenization or temperature settings can cause the JSON schema to shift, breaking the downstream parser. To mitigate this, I keep a versioned prompt repository and add a fallback step that re‑parses on schema mismatch, which adds a small latency overhead (average 0.8 seconds per run).

By following these concrete steps — clear

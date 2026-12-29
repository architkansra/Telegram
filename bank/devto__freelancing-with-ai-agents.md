# Freelancing with AI agents

# Freelancing with AI Agents

I run a solo freelance practice that delivers code reviews, data pipelines, and content automation to clients using AI agents. My workflow is built around a few concrete tools and measurable steps, which I describe below.

## Setting Up My AI Freelance Stack  

I start each project by provisioning a cloud instance with Python 3.11, GitHub CLI, and the OpenAI API key stored in a `.env` file. I install the LangChain library (`pip install langchain`) and pin the version to `0.0.345` to avoid breaking changes. For task orchestration I use GitHub Actions, defining a workflow that runs on push and triggers a script that calls the agent’s endpoint via `requests.post("https://api.openai.com/v1/chat/completions", json={...})`.  

My billing system is a simple Stripe account linked to a Notion database. I create a new page for each client, record the estimated hours, and set the hourly rate at $75. When the agent completes a task, I run a Python script that calculates the total tokens used (`response.usage.total_tokens`) and multiplies it by the token price (`$0.00002` per 1,000 tokens) to derive the cost, then adds my labor fee. The script outputs a JSON payload that I push to the Notion API, which automatically updates the invoice.

## Building the Agent  

1. **Prompt Design** – I craft a system prompt that defines the agent’s role (“You are a Python developer who writes clean, typed code”). I limit the context window to 4,000 tokens to keep costs predictable.  
2. **Tool Integration** – I add a `python_repl` tool via LangChain, allowing the agent to execute snippets and return results. I also attach a `search` tool that queries the Bing API (10 queries per day) for data lookup.  
3. **Memory Management** – I use a vector store (FAISS) to store recent interactions, limiting the size to 500 embeddings to balance recall and latency.  
4. **Testing** – I write unit tests with `pytest` for each tool wrapper, achieving 92 % code coverage.  

The agent runs on a modest 2 CPU, 8 GB RAM VM that costs $0.12 per hour. I monitor CPU usage with `htop` and set a hard limit of 3 hours per day to control expenses.

## Pricing and Client Communication  

When I present a proposal, I break down the estimate into three line items:  

- **Agent Setup** – 2 hours of initial configuration (cost $0.24)  
- **Execution** – estimated token usage (e.g., 15,000 tokens → $0.30) plus labor (e.g., 5 hours → $375)  
- **Maintenance** – 0.5 hours per week for updates (cost $0.06)  

I ask for a 30 % deposit via Stripe before starting work. The remaining balance is invoiced weekly, automatically generated from the Notion data. This structure lets clients see exactly where their money goes, reducing disputes.

## Real‑World Example  

A client needed a data cleaning pipeline that ingests CSV files from an S3 bucket, normalizes timestamps, and outputs a cleaned Parquet file. I broke the job into three steps:  

1. **Ingest** – Agent uses the `boto3` tool to list objects and download the file.  
2. **Transform** – Agent writes a Pandas script that parses dates with `dateutil` and drops rows with missing values

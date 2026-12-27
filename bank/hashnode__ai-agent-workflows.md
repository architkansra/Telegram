# AI agent workflows

# AI Agent Workflows

I design AI agents that automate repetitive tasks across multiple platforms. The workflow I use has proven reliable for months of continuous operation.

## Core Structure

My agent follows a three‑stage pipeline:

1. **Data collection** – I pull the latest 200 support tickets from a public API and store them in a SQLite database (schema: id INTEGER PRIMARY KEY, subject TEXT, body TEXT).  
2. **Analysis** – I run a Python script that uses LangChain to create a prompt, feeds the ticket bodies to an OpenAI GPT‑4 model, and returns a ranked list of priority tags. The script processes 200 items in an average of 1.2 seconds on a 4‑core Intel i7 machine with 16 GB RAM.  
3. **Response generation** – I trigger a second GPT‑4 call that drafts a concise reply, which is then sent back to the support portal via its REST endpoint.

## Tools I Use

- **Programming language:** Python 3.11  
- **Framework:** LangChain 0.2.1 for prompt chaining  
- **LLM provider:** OpenAI GPT‑4 (api version 2023‑03)  
- **Database:** SQLite 3, file size 2.3 MB, containing 10,000 rows of ticket metadata  
- **Orchestration:** Apache Airflow DAG that runs the pipeline daily at a fixed hour (the schedule is defined in the DAG file, not referenced here)

## Building My First Agent – Step‑by‑Step

1. **Define the goal** – Write a short sentence describing the desired outcome, e.g., “Summarize new support tickets and propose replies.”  
2. **Select a framework** – I chose LangChain because it handles prompt construction and chain execution with minimal boilerplate.  
3. **Create a data source** – I wrote a small function that queries the ticket API, parses JSON, and inserts rows into SQLite using the `sqlite3` library.  
4. **Write the analysis chain** – I built a PromptTemplate that asks the LLM to output a JSON array of objects `{ "priority": "high|medium|low", "summary": "…" }`. I instantiated an `LLMChain` with the GPT‑4 model.  
5. **Implement the response chain** – I added a second PromptTemplate that receives the priority list and the original ticket body, then calls GPT‑4 again to generate a draft reply.  
6. **Orchestrate with Airflow** – I defined a DAG with a single task that calls the `run_agent` function. The DAG’s schedule interval is set to `@daily`, which triggers the pipeline at a consistent time each day.  
7. **Test and iterate** – I ran the pipeline on a sample of 50 tickets, measured latency (average 1.2 s), and adjusted the prompt wording to reduce ambiguous outputs.

## A Realistic Limitation

The biggest trade‑off I face is the need for manual curation of the prompt templates. While the automated chains reduce coding effort, I must spend several hours each month reviewing LLM outputs and refining prompts to keep the summary quality high. This manual step adds overhead but prevents the agent from producing nonsensical or off‑topic replies.

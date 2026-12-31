# AI agent workflows

# AI Agent Workflows

I have built a reusable AI agent pipeline that runs on a small cloud VM and handles repetitive tasks without manual intervention. The system is constructed from a handful of well‑defined components, each with its own concrete configuration.

## Core components

- **Python 3.11** runtime inside a Docker container (image `python:3.11-slim`).  
- **LangChain** (v0.1.13) for chaining prompts and managing memory.  
- **OpenAI GPT‑4** API (completion endpoint `/v1/chat/completions`) accessed via the official Python client.  
- **gspread** (v6.1.0) for reading from and writing to a Google Sheet that serves as the task queue and result log.  
- **cron** inside the container to trigger the script at regular intervals (the schedule is defined as a fixed number of executions per day).

## Step‑by‑step workflow

1. **Queue creation** – At the start of each cycle the script reads up to 50 pending rows from the Google Sheet (the sheet is filtered by a “status” column set to “pending”).  
2. **Prompt assembly** – Using LangChain’s `PromptTemplate`, I build a prompt that includes the task description, a few exemplars, and a required output format. The prompt template contains placeholders that are filled with values from the row.  
3. **API call** – The assembled prompt is sent to the OpenAI API. I make three sequential calls per task: the first call extracts a structured JSON object, the second call validates the output, and the third call refines the result if needed. In practice this yields an average of 0.02 USD per call, so a single task costs about $0.06.  
4. **Result storage** – The final JSON is written back to the Google Sheet, updating the “status” column to “completed” and adding a “result_id” column for audit purposes.  
5. **Error handling** – If any API call returns a non‑200 status or the JSON schema validation fails, the row is moved to a “failed” tab and the script logs the exception with a timestamped message. The script then proceeds to the next queued row.

## Numbers that matter

- The container runs 24 hours a day and processes an average of 1,200 tasks per day.  
- Total daily API cost stays under $72, well within the budget allocated for the project.  
- The Google Sheet holds a maximum of 10,000 rows, which translates to roughly two weeks of backlog if the queue grows unchecked.  
- The Docker image is 250 MB, pulling about 150 MB of dependencies each time it is rebuilt.

## One honest limitation

The biggest trade‑off is the need for constant monitoring of the API latency. When response times exceed 3 seconds, the script’s overall throughput drops by roughly 30 %, and occasional time‑outs cause rows to be retried, which can double the processing time for a batch. To mitigate this, I run a lightweight health‑check container that pings the API endpoint every minute and alerts me via a Slack webhook when latency spikes. This added monitoring step introduces a small operational overhead, but it is the only way to keep the pipeline reliable without sacrificing cost efficiency.

Overall, the workflow delivers a repeatable, low‑cost solution for automating a wide range of text‑based tasks, and it can be adapted to other LLMs or data stores with minimal changes.

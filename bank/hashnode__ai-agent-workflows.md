# AI agent workflows

# AI Agent Workflows

I have built a system that runs multiple AI agents to handle repetitive tasks. Each agent follows a clear pipeline that I can describe step by step.

**1. Define the trigger**  
I set a webhook in Make that fires whenever a new row is added to a Google Sheet. The webhook URL points to a tiny Flask endpoint that receives a JSON payload containing the row ID and a short description.

**2. Orchestrate with LangChain**  
The Flask endpoint forwards the payload to a Python script that uses LangChain to chain three modules: a prompt template, a local Llama 2 7B model via Ollama, and a retrieval component that queries a Pinecone vector store for context. The script returns a JSON object with the generated answer and a confidence score.

**3. Persist results**  
The response is posted back to the original Google Sheet through the Google Sheets API. I also log each execution in a PostgreSQL table, recording the row ID, timestamp, prompt length, and output token count. In a typical day the system processes about 2,300 rows, with an average latency of 0.35 seconds per request.

**4. Monitor and iterate**  
I use Grafana to visualize latency and error rates from the PostgreSQL logs. When an agent’s error rate climbs above 2 %, I automatically create a Slack notification and pause its workflow until a human reviews the logs. The main limitation I accept is the extra maintenance overhead; keeping each agent’s dependencies up to date consumes roughly five hours per week.

Overall, this workflow lets me delegate routine content creation, data enrichment, and simple decision‑making to autonomous agents while retaining full visibility and control."

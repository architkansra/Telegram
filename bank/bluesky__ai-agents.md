# AI agents

# AI Agents: A Practitioner’s Guide

I build AI agents that automate repetitive earning workflows, and I’ll share the exact setup I use, the tools I rely on, and the trade‑offs I accept.

## Core Architecture  
I run each agent on a lightweight Docker container based on the official Python 3.11 image. The container is limited to 2 GB of RAM and 1 CPU core, which keeps costs predictable. I mount a persistent volume for the agent’s memory store, which I implement with SQLite (version 3.45) to keep state across restarts.

## Prompt Design  
I craft a prompt template that includes three fixed sections:  
1. **Goal** – a concise statement of the earnings target (e.g., “Generate a list of five micro‑task opportunities”).  
2. **Constraints** – a bullet list that caps the number of items (max 5) and sets a word limit (max 30 words per item).  
3. **Output format** – a JSON array with keys `title` and `payout`.  

I enforce the token limit by truncating the context to 3500 tokens before the agent receives the prompt, using the `tiktoken` library. This keeps latency under 150 ms on my 8‑core VM.

## Tool Integration  
I expose the agent’s capabilities through a REST endpoint built with FastAPI. The endpoint accepts a POST request with a JSON payload containing the task description, and returns the agent’s JSON response. I secure the endpoint with an API key stored in an environment variable, and I rate‑limit requests to 10 requests per second using the `slowapi` middleware.

## Testing Workflow  
1. I generate a synthetic dataset of 10 000 task descriptions using a custom script that pulls data from the OpenAI API.  
2. I run the agent on this dataset in batch mode, processing 500 items per run.  
3. I measure success by counting valid JSON responses that meet the constraints; in my tests I see a 96 % success rate.  
4. I log each run’s duration, memory usage, and error count to a Prometheus metrics endpoint for monitoring.

## Limitations and Trade‑off  
The primary limitation I accept is reduced interpretability: because the agent makes decisions based on internal reasoning, debugging a failed run often requires reproducing the exact prompt and inspecting the raw token stream. To mitigate this, I add a “reasoning trace” field to the output, but this increases response size by roughly 15 % and adds a small CPU overhead. I consider this trade‑off worthwhile because it preserves the agent’s autonomy while still providing enough transparency for post‑mortem analysis.

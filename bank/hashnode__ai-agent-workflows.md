# AI agent workflows

# AI Agent Workflows

I build and maintain AI agent workflows that automate repetitive tasks across multiple platforms.

My typical setup includes a Python script that triggers a n8n workflow via a REST API, which then calls a Google Sheet, a Slack webhook, and an OpenAI API.

**Step 1:** Create a trigger in n8n using the HTTP request node.  
**Step 2:** Parse the payload with a Code node written in Python 3.11.  
**Step 3:** Call the OpenAI completion API (gpt‑4o) with a temperature of 0.7.  
**Step 4:** Write the result to a Google Sheet via the Google Sheets node.  
**Step 5:** Post a summary to a Slack channel using the Slack webhook node.

The script runs on a DigitalOcean droplet with 2 GB RAM and processes an average of 150 requests per day. Each cycle consumes about 0.3 seconds of compute time and costs $0.02 in API fees.

The main trade‑off is latency; the HTTP‑to‑Slack round‑trip adds roughly 1–2 seconds, which can be noticeable for time‑sensitive interactions.

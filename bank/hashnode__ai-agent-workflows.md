# AI agent workflows

# AI Agent Workflows

I design AI agent workflows that move data between services, process requests, and store results. My setup uses a trigger service, a serverless function, an AI API, and a destination database, all connected by simple webhooks.

**Trigger** – I watch a Google Sheet for new rows using the Google Sheets API. Each day I see about 100 new entries, which generate a webhook payload.

**Middleware** – A Python function runs on AWS Lambda (runtime 3.9). The function receives the webhook, extracts the relevant fields, and builds a prompt.

**AI call** – The function sends the prompt to OpenAI’s text‑davinci‑003 model. I limit each request to 800 tokens, which costs roughly $0.03 per call.

**Post‑processing** – The model’s JSON response is validated with the jsonschema library, then written to an Airtable base via its API (rate‑limited to 5 requests per second).

**Notification** – Finally, I post a concise summary to Slack using an Incoming Webhook URL, keeping the message under 200 characters.

**Numbers** – I handle roughly 50 workflow executions per day. Each execution averages 250 ms of latency, so the total end‑to‑end time is about 12‑15 seconds. Monthly cost stays near $1.50.

**Limitation** – The primary trade‑off is latency; each network hop adds time, making the workflow unsuitable for real‑time use cases that require sub‑second responses.

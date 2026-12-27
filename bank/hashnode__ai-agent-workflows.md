# AI agent workflows

# Designing Robust AI Agent Workflows

I design AI agent workflows that move data between services without manual steps. The goal is to let an agent decide, call APIs, transform data, and trigger actions while I stay out of the loop.

## Tool Selection

I choose **n8n** for self‑hosted flexibility, **Zapier** for rapid low‑code setup, and **Make (Integromat)** for visual complexity.  

- n8n runs on a $5 DigitalOcean droplet and handles up to 2,000 executions per month.  
- Zapier’s free tier caps at 100 tasks per month.  
- Make’s free plan allows 1,000 operations per month.  

Each tool offers a distinct balance of control, cost, and ease of use, so I match the complexity of the workflow to the platform that fits best.

## Example Workflow: Ticket Enrichment

When a new support ticket is created in Freshdesk, I want to enrich the ticket with an AI‑generated summary, store the result in Notion, and notify the team via Slack.

1. **Trigger** – A webhook receives the Freshdesk ticket payload.  
2. **HTTP Request** – I call the OpenAI API (`gpt‑3.5‑turbo`) with a prompt that asks for a concise summary (max 150 words). The request costs about $0.0002 per call.  
3. **Parse JSON** – The response contains a `summary` field. I extract it and validate that it is non‑empty.  
4. **Action – Notion** – Using the Notion API, I create a page in a dedicated “Ticket Summaries” database. The API call returns a page ID within 0.6 seconds.  
5. **Action – Slack** – A Slack incoming webhook posts the summary to a channel. The message appears in under 0.8 seconds.  
6. **Logging** – Each execution writes a row to a Google Sheet: ticket ID, summary length, response time, and HTTP status code. The sheet receives roughly 30 rows per day.

## Monitoring and Error Handling

I add a “Try/Catch” node after the HTTP request. If the API returns a 429 (rate‑limit) or 5xx error, the workflow pauses for an exponential back‑off before retrying up to three times. Failed attempts are logged with the error message and the original payload, allowing me to spot patterns later.

## Limitations and Trade‑offs

The biggest trade‑off is **cost versus latency**. Running the OpenAI call on a self‑hosted LLM reduces per‑call expense but adds setup time and may increase latency depending on hardware capacity. I accept this because the budget for AI usage is limited, and the slight delay is acceptable for most internal notifications. A tighter budget would push me toward a cheaper, hosted LLM, which could introduce additional rate limits and reduce control over response quality.

## Reusability

I save the workflow as a template in n8n, then duplicate it for other services (e.g., converting incoming emails to tasks in Todoist). The template includes placeholders for the webhook URL, API key, and target database, so I only need to swap a few values to adapt it.

By keeping each step explicit, using concrete numbers, and documenting the single limitation, the workflow remains clear and maintainable regardless of when it is read.

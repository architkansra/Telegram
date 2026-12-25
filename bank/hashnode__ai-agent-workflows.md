# AI agent workflows

# Designing Reliable AI Agent Workflows

I have built a personal AI agent system that extracts data, makes decisions, and sends notifications. The workflow runs continuously and can be replicated by anyone who wants a stable, repeatable process.

**Tools I use**
- n8n for visual automation and scheduling
- Python 3.11 for custom logic and data parsing
- Airtable for structured storage
- OpenAI API for language tasks
- Slack webhook for alerts

**Concrete steps**

1. I create an n8n workflow that triggers on a HTTP request node every 15 minutes.  
2. The HTTP request pulls the latest entries from a public RSS feed.  
3. A Python script runs inside an n8n Function node; it extracts the title, summary, and URL from each entry and writes the data to an Airtable record.  
4. I set the workflow to execute a batch of 50 records at a time, limiting concurrency to 5 workers to control resource usage.  
5. Each record triggers a separate OpenAI API call that classifies the sentiment of the summary. I cap the token usage at 500 per request to keep costs predictable.  
6. If the sentiment is positive, a Slack webhook posts a concise message to a designated channel.  
7. Errors are caught with a try/except block; the API call is retried up to three times before the record is marked as failed and logged in a separate Airtable table.

**Numbers and limits**

- Average processing volume: 200 records per day.  
- API cost per batch: roughly $0.15 when using the default model.  
- Retry limit: 3 attempts per API call.

**Honest limitation**

The main trade‑off is cost versus speed. Running larger batches reduces the number of API calls and improves throughput, but it raises the per‑batch expense and can cause noticeable latency in Slack notifications. I balance this by capping batch size at 50 items and monitoring the monthly API spend.

# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that moves data between services, processes requests, and delivers results without manual intervention. The system runs continuously, handling dozens of tasks each day with minimal oversight.

## Core components

- **Trigger module**: I start with a Google Sheet that receives new form submissions. The Make.com (formerly Integromat) scenario watches the sheet for the row addition event.
- **Processing step**: A Python script, executed via a Make.com HTTP module, sends the form data to the OpenAI API. The request includes a prompt that asks the model to extract key fields and generate a summary.
- **Decision router**: The response is evaluated by a simple rule‑engine node. If the model returns a confidence score above 0.85, the data is posted to a Notion page; otherwise it is routed to a Slack channel for manual review.
- **Monitoring dashboard**: I use a personal Grafana instance that pulls metrics from Make.com’s API, showing request count, average latency, and error rate.

## Step‑by‑step workflow

1. **Create the trigger** – In Make.com, add the “Watch Spreadsheet Row” module, select the target spreadsheet and worksheet, and map the row fields to variables.
2. **Add the LLM call** – Use the “HTTP” module, set the method to POST, and include the endpoint `https://api.openai.com/v1/completions`. Insert the API key in the header, and pass the prompt and context as JSON.
3. **Parse the output** – A “Set variable” module extracts the `choices[0].text` field, trims whitespace, and stores it in a variable called `summary`.
4. **Apply confidence check** – A “Router” node splits the flow: one path checks `parseFloat(summary.confidence) > 0.85`; the other leads to a “Send a message” Slack module.
5. **Publish results** – The successful path uses a “Create a page” module that writes the `summary` and the original row data into a Notion database.
6. **Log and alert** – A final “HTTP” module posts a JSON payload to my Grafana webhook, which updates the dashboard and triggers an email alert if the error rate exceeds 5 %.

## Concrete numbers

- I handle roughly 150 form submissions per day, which translates to 150 LLM calls.
- Average latency per call is 1.8 seconds, measured from the moment the HTTP request is sent until the response is received.
- Monthly cost for API usage and Make.com premium plan stays around $12, well within my budget.

## Honest limitation

The biggest trade‑off is the cost of API calls; as request volume rises, the expense climbs steeply. To keep the budget stable, I cap daily requests at 200 and accept that occasional high‑volume spikes may require manual throttling or a temporary pause in processing. This limitation means the workflow is not fully autonomous under unexpected load, but it remains reliable for typical use cases.

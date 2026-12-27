# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that runs without human intervention. Below is the exact setup I use, with concrete tools, numbers, and a single limitation I keep in mind.

## 1. Define the Trigger and Goal  
I start by deciding what event starts the agent. In my case, a new row is added to a Google Sheet when a lead is captured. I set up three webhook triggers in Make (formerly Integromat) that watch for the `new_row` event. Each trigger fires only when the `status` column equals `new`, ensuring the agent runs exactly when needed.

## 2. Choose an Orchestration Platform  
I run the workflow on Make because it offers a visual node editor and supports HTTP requests, data mapping, and error handling. I install the Make runtime in a Docker container on a modest VPS (2 CPU, 4 GB RAM). The entire diagram consists of five nodes: webhook, HTTP request, JSON parser, Google Sheets update, and a Slack notification.

## 3. Call the Language Model  
The core of the agent is a call to OpenAI’s GPT‑3.5‑turbo endpoint. I send a POST request with a JSON payload that includes the lead’s name, email, and a brief description. I allocate a maximum of 1500 tokens per request, which costs roughly $0.02. The response is parsed with a JSON node that extracts the recommended follow‑up action and the confidence score.

## 4. Store and Act on the Result  
After parsing, I write the recommendation back to the same Google Sheet, filling the `suggested_action` column. I also log the confidence score in a separate `log` sheet. This two‑sheet approach keeps the main data intact while providing an audit trail. The update operation typically takes under 200 ms.

## 5. Add Error Handling and Notification  
I wrap the HTTP request in a Try/Catch block. If the API returns a 429 (rate‑limit) or any non‑2xx status, the workflow jumps to an error node that sends a Slack alert with the error details. I also enable a retry mechanism that attempts the request up to three times before marking the run as failed.

## 6. Limitation and Trade‑off  
The biggest trade‑off I accept is cost versus latency. Each GPT call adds latency (average 800 ms) and a small expense. To keep the workflow cheap, I limit the prompt length to 300 tokens, which reduces response quality for complex queries. Balancing speed, accuracy, and cost is an ongoing decision.

## 7. Maintenance Tips  
- Keep the Docker image updated monthly to incorporate security patches.  
- Monitor the Slack channel for error alerts; resolve them within 24 hours.  
- Review the log sheet weekly to spot patterns that may require a prompt tweak.

This workflow demonstrates how a clear trigger, a lightweight orchestration tool, a well‑scoped LLM call, and robust error handling can create an autonomous AI agent that operates reliably over months without manual oversight.

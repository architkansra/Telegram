# AI agent workflows

# AI Agent Workflows

## Overview
I design AI agent workflows that automate repetitive tasks across multiple platforms. The core is a sequence of actions triggered by a user prompt, executed by a language model, and orchestrated with tools.

## The Core Components
- **Prompt engineering** – I write prompts that ask the model to output JSON with specific fields. Example: “Extract the customer's name, order total, and shipping address from the text below and return as JSON.”
- **Orchestration** – I use LangChain to chain together components: input → LLM → parser → external API call → response.
- **Execution** – I host the LLM via a cloud function (AWS Lambda) with 256 MB memory, which costs about $12 per month.

## Step‑by‑Step Workflow
1. **User input** – I receive a text snippet via a web form (HTML form POST to a Node.js endpoint). The endpoint forwards the payload to a message queue (Amazon SQS) with a visibility timeout of 30 seconds.
2. **Processing** – A Lambda function pulls the message, invokes the LLM through the OpenAI API (model davinci‑003). I set the temperature to 0.2 to keep outputs deterministic. The API call costs $0.0008 per 1,000 tokens; a typical request uses 150 tokens, so the cost per run is roughly $0.00012.
3. **Parsing** – The LLM returns a JSON string. I use a Python script with the `json` module to validate the schema (pydantic model). If validation fails, the script retries up to 2 times before sending the original input to a fallback LLM (GPT‑3.5).
4. **External integration** – Successful validation triggers a POST request to a CRM API (HubSpot) to create a contact. The request includes the parsed fields. The CRM response is logged to a Google Sheet via the Google Sheets API (spreadsheets.values.update).
5. **Response to user** – The Lambda returns a concise confirmation (e.g., “Your order has been recorded”) to the web form, which displays it to the user.

## Tools and Numbers I Rely On
- **LangChain** (v0.0.312) for prompt‑to‑code bridging.
- **OpenAI API** (davinci‑003) – $0.0008 per 1,000 tokens.
- **AWS Lambda** – 256 MB memory, 128 ms average execution time.
- **Amazon SQS** – 10‑message batch, 30‑second visibility timeout.
- **Google Sheets API** – 5 writes per second free tier.
- **HubSpot CRM** – 1,000 API calls per month included in the free tier.

## One Honest Limitation
The main trade‑off is latency versus control. Because the LLM call and external API requests happen synchronously, the end‑to‑end response time averages 1.2 seconds, which can be too slow for real‑time chat interfaces. To keep latency low I sometimes skip the validation step, accepting a 2 % error rate in parsed data. This reduction in safety improves speed but introduces occasional mismatches between the recorded information and the original input.

## Why It Works
By keeping each component small, stateless, and well‑defined, the workflow remains robust even when one part experiences a temporary outage. The modular design lets me swap the LLM provider, the CRM system, or the spreadsheet destination without rewriting the entire chain. I can scale the queue to handle 5,000 messages per day with the same

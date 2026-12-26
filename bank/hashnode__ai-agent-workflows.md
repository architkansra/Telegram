# AI agent workflows

# AI Agent Workflows: A Practitioner's Guide

I build AI agent workflows that run automatically without manual intervention. The system I use handles thousands of prompts each month, each step is coded, configured, and monitored with specific tools.

## 1. Define the Trigger  
I start with a webhook endpoint created in Make.com. When a POST request arrives, the scenario launches. The endpoint receives a JSON payload that contains the user’s question and a unique identifier. I configure the webhook to accept only HTTPS traffic and to verify a secret token, which prevents unauthorized calls.

## 2. Gather Context Data  
The first module in the scenario calls a PostgreSQL database using the `psql` client. I query a table that stores the last 30 days of conversation history for the given identifier. The query returns up to 10 previous exchanges, which I limit to 2 KB of text to stay within token limits. I then concatenate the history with the new question into a single prompt string.

## 3. Engineer the Prompt  
I use LangChain to assemble the prompt. The template includes a system message that instructs the model to answer concisely, a user message containing the combined text, and a temperature setting of 0.7. I also add a “stop” sequence consisting of two newline characters so the model knows where to end its response.

## 4. Call the LLM  
The scenario sends the prompt to the OpenAI API via the official Python client. I set `max_tokens` to 256 and `timeout` to 5 seconds. Each request costs roughly $0.002 per 1 000 tokens and returns a response in an average of 0.8 seconds. I capture the request ID for later debugging.

## 5. Post‑Processing  
After receiving the response, I run a lightweight Python script that extracts a JSON object from the text using a regular expression. The script validates that the JSON conforms to the expected schema (fields: `answer`, `source`, `confidence`). If validation fails, the scenario logs the raw response to a file in Amazon S3 and sends an alert to Slack via a webhook.

## 6. Store the Result  
When the JSON is valid, I insert a row into the same PostgreSQL table used in step 2. The new row includes the identifier, the generated answer, the confidence score, and a timestamp stored as a Unix epoch value. This allows me to query the full history later without relying on external logs.

## 7. Monitoring and Alerts  
I enable Make.com’s built‑in error handling. If any step throws an exception, the scenario stops and posts a message to a dedicated Slack channel. I also set up a daily summary email that lists the total number of executions, the average response time, and the total cost incurred. The email uses data from the PostgreSQL `metrics` table, which I update after each run.

## Honest Limitation  
The primary trade‑off is between response quality and compute cost. Lowering the temperature to 0.2 improves factual consistency but reduces creativity, while raising the `max_tokens` limit expands answer length at the expense of higher token consumption and longer latency. I balance these factors by adjusting the temperature per use case rather than applying a single setting across the entire workflow.

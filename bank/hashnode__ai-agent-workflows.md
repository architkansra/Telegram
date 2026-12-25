# AI agent workflows

# AI Agent Workflows: A Practitioner's Guide  

I have built AI agent workflows for multiple clients, and I share the exact steps, tools, and numbers that keep the system running reliably.  

## Define the trigger  
I start the workflow when a new support ticket is created in Zendesk. A webhook fires automatically and sends the ticket payload to an AWS Lambda function. The Lambda runs on a 15‑second timeout and returns a 200 response to acknowledge receipt.  

## Orchestrate with LangChain  
Inside the Lambda, I import Python 3.11 and the LangChain library (version 0.0.348). I construct a chain that:  

1. extracts the ticket subject and body,  
2. passes the text to OpenAI’s GPT‑4 model with a prompt that asks for the likely intent,  
3. routes the intent to a decision node that selects a response template, and  
4. writes the final response back to the ticket via the Zendesk API.  

The chain processes roughly 120 tickets per hour on a single Lambda instance.  

## Persist context in Notion  
After the response is sent, I update a Notion database that stores a concise log. The table includes the fields ticket_id (text), summary (short paragraph), decision (selected template), response (full reply), and status (completed or needs review). I use the Notion API (v2022‑06‑28) and set the page size to 100 entries per request to stay within rate limits.  

## Human‑in‑the‑loop review  
Every 30 minutes I run a Python script that pulls any rows where status is “needs review.” I open those rows in a browser, verify the AI’s decision, and edit the response if necessary. The script logs the time spent per review; on average I spend 4 minutes per ticket, which adds about 8 hours per week to my workload.  

## Concrete numbers and tools  
- **LangChain version:** 0.0.348  
- **Python version:** 3.11  
- **OpenAI model:** GPT‑4 (api version 2023‑03‑15)  
- **AWS Lambda memory allocation:** 256 MB  
- **Notion API request limit:** 100 pages per minute  
- **Tickets processed per Lambda run:** up to 150  

## One honest limitation  
The manual review step is the biggest trade‑off. While the AI handles routine tickets quickly, I must allocate dedicated time each week to verify its outputs, which reduces overall throughput. I have explored auto‑approval based on confidence scores, but that introduces false‑positive risk, so I keep the review step as a safety net.  

## Summary of steps  
1. Capture a new ticket via webhook → Lambda.  
2. Run a LangChain chain (Python 3.11, GPT‑4) to determine intent and select a response.  
3. Send the response back to Zendesk.  
4. Log the interaction in a Notion database.  
5. Review flagged tickets every 30 minutes with a Python script.  

By following these concrete steps and using the listed tools, I maintain a reliable AI agent workflow that can be referenced months later without losing relevance. The system’s speed and accuracy are balanced by the necessary human oversight, which remains the key limitation.

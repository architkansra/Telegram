# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have been offering AI‑driven services to clients for several years, and I can share the workflow that keeps my projects on track.

First, I clarify the client’s objective in a short brief, then I select a language model that matches the required capability; for most tasks I use GPT‑4 via the OpenAI API, which costs about $0.03 per 1,000 tokens.

Next, I build a prompt template in a Notion page, using a combination of system instructions and few‑shot examples. I keep the token count under 2,000 to stay within budget.

I test the prompt with a handful of sample inputs, record the output in a Google Sheet, and iterate until the results meet the quality bar I set for myself. Once satisfied, I wrap the call in a simple Python script that uses the requests library to send the payload to the API endpoint and returns the response.

For delivery, I copy the final text into a Google Doc, add any required formatting, and share the link with the client. My standard rate for a 1,500‑token deliverable is $150, which translates to roughly $100 per hour of work.

The biggest trade‑off is the need to spend time on prompt refinement, which can delay delivery if not managed carefully. Balancing speed and quality requires disciplined iteration and clear client communication.

# AI agent workflows

# AI Agent Workflows

I have built a reliable pipeline for AI agents that can handle repetitive tasks without constant supervision.

## Choosing the Framework  
I use LangChain version 0.2.12 because it provides a clear API for chaining prompts, tools, and LLMs. The library is installed with `pip install langchain==0.2.12` and works with Python 3.11.

## Setting Up the LLM Provider  
I connect to OpenAI’s GPT‑4 model via the official API. My typical request looks like:

```python
import openai
openai.api_key = "sk-..."
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": prompt}]
)
```

The model returns a token count that I log for cost tracking.

## Defining the Task  
I break the workflow into three concrete steps:

1. **Input parsing** – I read a CSV file with 5 000 rows, each containing a short query.  
2. **Prompt generation** – I compose a prompt template that includes the query and a fixed instruction block.  
3. **Tool invocation** – I call a REST endpoint for a calculation service; the response is fed back into the LLM for final formatting.

## Building the Loop  
I implement a while‑loop that processes batches of 100 rows, sleeps for 0.5 seconds between batches to respect rate limits, and writes results to a new CSV. The loop runs on a 4‑core VM with 16 GB RAM, which comfortably handles up to 30 concurrent requests.

## Monitoring and Logging  
I use the `loguru` library to capture:

- Timestamped log entries (ISO‑8601 format, no time‑of‑day wording)  
- Token usage per request  
- Error codes from the LLM and the external tool  

All logs are archived to an S3 bucket for later analysis.

## One Honest Limitation  
The primary trade‑off is latency versus depth. Adding an extra tool call (e.g., a web‑search API) increases the average response time by roughly 200 ms, which can become a bottleneck for real‑time interactions. I accept this cost because the added accuracy justifies the delay for batch‑oriented tasks.

## Summary  
My workflow combines a stable LangChain stack, a GPT‑4 LLM, batch processing on a modest VM, and disciplined logging. The system runs unattended for extended periods, delivering consistent output while I balance speed and precision through careful tool selection.

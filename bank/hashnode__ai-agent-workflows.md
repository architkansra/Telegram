# AI agent workflows

# Designing Robust AI Agent Workflows

I have built AI agent workflows that deliver consistent results without manual oversight. The following outline details the concrete steps, tools, and numbers I use, along with a realistic limitation I have encountered.

## Define the Agent’s Objective

I start by writing a single sentence that captures what the agent must accomplish.  
Example: “Summarize a news article and extract the main quote.” This clear objective keeps the workflow focused and measurable.

## Choose the Core Language Model

I use the OpenAI GPT‑4 API via the official Python client.  
- **Model version:** `gpt-4o`  
- **Token budget:** 2000 tokens per request (including prompt and response)  
- **Rate limit:** 60 requests per minute (adjustable through client settings)

## Set Up Orchestration with LangChain

I employ LangChain version 0.1.10 to manage prompts, memory, and tool calls.  
- **Prompt template:** a Jinja‑style string that inserts the article URL and desired output format.  
- **Memory store:** SQLite database (`memory.db`) that persists conversation history across invocations.  
- **Tool configuration:**  
  - **Search tool:** `requests` to call a news API, returning up to 5 article snippets.  
  - **Calculator tool:** `python` execution via ` subprocess` for numeric queries.  

## Build the Execution Loop

The loop runs until the agent signals completion:

1. **Receive input** – the article URL and any user modifiers.  
2. **Load context** – fetch prior conversation rows from `memory.db` and inject them into the prompt.  
3. **Call the LLM** – send the assembled prompt to GPT‑4, receive the response.  
4. **Parse the response** – extract the summary and the quote using a simple regex pattern.  
5. **Store the turn** – append the new exchange to `memory.db`.  
6. **Decision check** – if the summary meets length criteria (e.g., ≤150 words) and the quote is present, break the loop; otherwise, repeat with updated modifiers (e.g., “include more context”).

## Resource Allocation

I run the workflow on a small virtual machine:  
- **CPU:** 2 vCPU cores  
- **RAM:** 8 GB  
- **Disk:** 20 GB SSD (sufficient for the SQLite file and logs)  

## Monitoring and Logging

Each turn is logged with a unique integer ID and a short description of the action (e.g., “call_llm”, “extract_quote”). The log file (`workflow.log`) is rotated daily to prevent unbounded growth.

## Realistic Limitation

The primary trade‑off I have observed is the **latency introduced by the persistent memory store**. Adding more context entries can increase the time to retrieve and inject history, sometimes adding 200–500 ms per request. To mitigate this, I limit the memory size to the most recent 10 exchanges, which balances responsiveness with context richness.

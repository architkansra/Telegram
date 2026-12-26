# AI agent workflows

# Designing Robust AI Agent Workflows

I start by defining the agent’s purpose in a single sentence, then map the exact steps it must execute. For example, an onboarding assistant must greet the user, collect three pieces of information, validate each entry, and store the data.

**Step 1 – Choose the core language model**  
I use Python 3.11 with the LangChain framework. The LLM endpoint is OpenAI’s GPT‑3.5‑turbo, accessed via the official API key. I set the temperature to 0.2 to keep outputs deterministic and the context window at 4096 tokens to retain conversation history.

**Step 2 – Set up structured memory**  
I create a PostgreSQL database with a `conversation_log` table that stores `session_id`, `timestamp`, `user_message`, and `agent_response`. Each turn inserts a row, and a separate `memory_cache` table holds the last 2000 tokens of context for fast retrieval. This design lets the agent reference past interactions without re‑sending the entire history.

**Step 3 – Implement tool integration**  
I define three custom tools:  
- `lookup_user(id)` – queries an internal user directory via a REST call, returning a JSON object.  
- `calculate_total(items)` – runs a Python function that sums a list of numeric values and returns the result.  
- `send_email(to, subject, body)` – posts to an SMTP gateway, confirming success with a 200 response.  

In the workflow code, I chain these tools using LangChain’s `ToolNode`. For instance, after the user provides an ID, the agent calls `lookup_user(id)`, receives a dictionary, and proceeds to the next step.

**Step 4 – Define the flow logic**  
The script follows a linear sequence with explicit error handling:  

1. Receive user message from a RabbitMQ queue.  
2. Extract the required parameters (e.g., `user_id`, `item_list`).  
3. Call `lookup_user(user_id)`; if the response status is not 200, log the failure and return a “could not verify” message.  
4. Pass the validated data to `calculate_total(item_list)`; if the function raises a `ValueError`, inform the user and abort.  
5. Use `send_email` to deliver the final confirmation, then write a summary row to `conversation_log`.  

Each step is wrapped in a try/except block, and the agent logs execution time in milliseconds using the `time` module. Typical latency for the full flow is under 800 ms on the VM.

**Step 5 – Monitoring and logging**  
I instrument the container with Prometheus metrics: `agent_requests_total`, `tool_calls_success`, and `tool_calls_error`. A Grafana dashboard displays the current error rate, which I keep below 0.5 %. Alerts trigger if the error rate exceeds 1 % for five consecutive minutes.

**Honest limitation**  
The main trade‑off is cost versus control. Running the LLM at a higher temperature improves creativity but increases token consumption, raising monthly API expenses by roughly 30 %. Conversely, a low‑temperature setting keeps costs low but makes the agent overly rigid, reducing its ability to handle ambiguous user queries. I balance this by using a moderate temperature (0.2) and fall back to a rule‑based check for edge cases, accepting a slight reduction in flexibility for predictable budgeting.

# AI agent workflows

# Building Reliable AI Agent Workflows

I first started building AI agent workflows when I needed to automate a repetitive data-validation task that took my team about twelve hours a week. What began as a simple script grew into a multi-step pipeline where the agent plans its approach, calls tools, checks results, and either proceeds or retries. If you’re looking to set up something similar that stays functional regardless of when you read this, here’s what the actual workflow looks like from my end.

### The Core Loop

Every reliable workflow I’ve built follows the same four-phase pattern. I don’t try to force a single “agentic” model to do everything; instead, I split responsibilities across stable components.

1. **Planning** – The agent breaks the user’s request into discrete steps. I typically ask it to output a JSON list of actions, each with a clear objective and expected output format. This makes the rest of the pipeline predictable.
2. **Tool Use** – Each step either retrieves information (a search, a database query, a file read) or performs an action (creating a document, triggering an API call). I assign one primary tool per step and set a hard timeout of thirty seconds. If the tool doesn’t return a structured result within that window, the step is marked failed and the workflow moves to the error handler.
3. **Validation** – After each tool call, the agent checks whether the output matches the expected schema. If it doesn’t, the agent either reformats the result or logs the mismatch and proceeds to the next step with a “best-effort” flag. This keeps the pipeline moving rather than stalling on a single bad piece of data.
4. **Memory & State** – I keep a running JSON log that records every step’s input, output, success/failure status, and execution time. This log becomes the source of truth for debugging and for the next run of the workflow.

### Concrete Tool Stack (Evergreen Choices)

I’ve settled on a combination that doesn’t depend on a specific model’s release cycle:

- **LangGraph** for orchestrating the graph of steps and persisting state between runs.
- **SQLite** as the lightweight memory store—fast enough for local development, easy to migrate to Postgres if the workload grows.
- **OpenAI function calling** (or any JSON-mode-capable LLM) for the planning and validation phases. I keep the model name in a config file so I can swap it without rewiring the rest of the system.
- **A small Python wrapper** that handles timeouts, retries (max two attempts per step), and exits with a summary JSON.

I typically set the retry limit to two per step. On the third failure, the workflow aborts that branch and flags the overall task for human review. This keeps automation useful without spiraling into infinite loops.

### A Number I Watch

One concrete metric I’ve found useful: average step execution time. In my setup, successful steps average about 1.2 seconds. If a step consistently takes over three seconds, it’s usually a sign that the tool call is too complex or the LLM is overthinking. I nudge the prompt to be more specific (“Return only the ID and price, no explanation”) and the time drops back down. Tracking this per step has cut my total workflow runtime by roughly forty percent over a few iterations.

### The Honest Trade-Off

The main limitation I’ve encountered is the cost-to-automation ratio. Each tool call incurs a small fee, and the more steps an agent handles independently, the higher the per-task cost becomes. I’ve found that capping the total number of LLM calls per workflow at fifteen keeps most tasks under a dollar in API costs, but it also means I can’t automate deeply complex, multi-domain tasks without either raising the budget or bringing a human back into the loop for the most

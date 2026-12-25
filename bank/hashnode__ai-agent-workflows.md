# AI agent workflows

# My Framework for Unattended AI Agent Workflows

I stopped trusting single-prompt automations after a lead-enrichment script hallucinated a phone number and sent it to a client. The prompt looked perfect in isolation, but once it ran against real data, the model invented a format and kept going. That taught me the difference between an LLM call and an agent workflow.

A chain is fixed: step A, then step B, then step C. An agent workflow is a loop. The model receives a goal, chooses a tool, executes it, reads the output, and decides whether to call another tool or finish. It repeats until a condition is met or a limit is hit.

## The components I standardize on

Every workflow I build uses the same four pieces:

1. **LLM with function calling.** I use an OpenAI-compatible API so the model can return structured tool requests instead of free text.
2. **Tool definitions.** Each tool is a JSON schema with a name, description, and parameters. I keep descriptions under 100 characters so the model can distinguish them quickly.
3. **State store.** I write every tool input and output to a SQLite table keyed by `run_id`. If a workflow breaks at step four, I can replay from step three without re-running the expensive first calls.
4. **Orchestrator loop.** A Python script manages the conversation history, enforces iteration caps, and parses tool results back into the message stream.

## A concrete example: document triage

I run a workflow that processes incoming PDFs, extracts vendor names, matches them against an internal database, and flags mismatches for review. Here is the loop:

1. **Parse PDF.** Tool returns raw text and page count.
2. **Extract entities.** LLM reads the text and calls `extract_entities` with fields `vendor_name`, `total_amount`, `invoice_date`.
3. **Match database.** Tool queries PostgreSQL and returns `match_status` and `confidence_score`.
4. **Decide.** If `confidence_score` is below 0.85, the workflow calls `create_ticket` and stops. Otherwise it writes to the approved ledger and stops.

I cap the loop at six iterations. If the model has not produced a final answer by then, the orchestrator raises a `MaxIterationsExceeded` error and routes the document to a human queue.

## The orchestrator in pseudocode

```python
def run_agent(goal, tools, max_iterations=6):
    messages = [{"role": "user", "content": goal}]
    state = {}

    for iteration in range(max_iterations):
        response = llm.chat(messages, tools=tools)

        if response.is_final_answer():
            return response.content, state

        tool_name = response.tool_call.name
        tool_args = response.tool_call.arguments

        result = execute_tool(tool_name, tool_args)
        state[iteration] = {
            "tool": tool_name,
            "args": tool_args,
            "result": result
        }

        messages.append({
            "role": "tool",
            "content": json.dumps(result)
        })

    raise MaxIterationsExceeded(goal)
```

Each tool call gets a 30-second timeout. If a tool hangs, the workflow fails fast instead of holding the LLM context open indefinitely.

## Tool design rules I follow

- **One tool does one thing.** `search_database` only queries. It does not format, email, or log.
- **Descriptions are for the model, not humans.** I write them as imperative instructions: "Retrieve customer record by email address."
- **Return JSON, not prose.** Tool outputs are machine-readable so the next LLM turn can parse them without regex.
- **Never expose destructive tools to an unattended

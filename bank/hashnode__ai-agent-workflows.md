# AI agent workflows

# Building AI Agent Workflows That Don't Loop Forever

I spent a month debugging an agent that kept rewriting the same SQL query. It had access to a database, a web search tool, and a code interpreter. The goal was simple: pull revenue data and flag anomalies. Instead, it generated three variations of the same join, hit a token limit, and restarted. That loop taught me the difference between an LLM call and an agent workflow.

An LLM call is stateless. You send a prompt, you get a completion, and the conversation ends. An agent workflow is a loop. The model proposes an action, a tool executes it, the result comes back, and the model decides what to do next. That loop is where the value lives, and it is also where most agent projects break.

## The loop I use

Every agent workflow I build follows four steps:

1. **Plan**: The model decides which tool to call and what arguments to use.
2. **Execute**: A tool runs outside the model—querying a database, calling an API, running code.
3. **Observe**: The tool result is fed back into the model as context.
4. **Reflect**: The model decides whether the task is complete, needs correction, or requires another tool call.

I cap this loop at eight iterations. If the agent has not produced a final answer by then, it stops and returns a structured error. Without that cap, a bad tool definition can cause the agent to cycle forever, burning tokens and time.

## Tools and stack

For orchestration, I use LangGraph. It lets me define the workflow as a state machine where each node is either an LLM call or a tool execution, and edges carry the conversation history between them. For memory, I connect a vector database so the agent can retrieve relevant documents from previous runs. For the model itself, I route planning steps to a larger model and execution steps to a smaller, cheaper one.

The specific providers matter less than the boundaries between them. I keep the system prompt under 1,500 tokens. I set temperature to 0.1 for tool-calling steps so the arguments are deterministic, and 0.7 for planning steps so the agent can explore alternatives. Each tool execution has a 45-second timeout. If a tool fails, the agent gets two retries before the workflow escalates to a human reviewer.

## A concrete example

Here is how a research assistant workflow looks in practice:

- **Input**: "Find competitors of Acme Corp and summarize their pricing models."
- **Step 1**: Planner calls a web search tool with the query "Acme Corp competitors pricing."
- **Step 2**: Search returns five URLs. The workflow stores them in state.
- **Step 3**: Planner calls a scraper tool on the first two URLs.
- **Step 4**: Scraper returns HTML. The workflow extracts text and compresses it to under 4,000 tokens.
- **Step 5**: Planner calls a summarizer tool on the compressed text.
- **Step 6**: Summarizer returns a draft. The reflector checks whether all competitors are covered.
- **Step 7**: If gaps remain, the planner calls the scraper on the remaining URLs. Otherwise, it returns the final summary.

State is saved after every step in Postgres. If the workflow crashes at step 4, I can resume from step 4 instead of restarting from the beginning.

## Guardrails that matter

Tool definitions are the most common failure point. I write them as strict JSON schemas with required fields and enum values where possible. A vague tool like `search_web(query: string)` causes more errors than `search_web(query: string, max_results: int, date_range: enum)`.

I also separate the model's reasoning channel from its action channel. The model writes its internal

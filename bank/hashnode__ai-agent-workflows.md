# AI agent workflows

# Building Deterministic AI Agent Workflows

I spent three months debugging a single agent loop before I realized the problem wasn't the model—it was the state machine. I had built what looked like an autonomous agent: it read an input, picked a tool, executed it, and wrote a result. In practice, it wandered. It called the same API twice, forgot context between steps, and occasionally fabricated a tool name. Once I stopped treating the agent like a chatbot and started treating it like a state machine with explicit checkpoints, the failure rate dropped from roughly 40 percent to under 5 percent.

Here is the pattern I use, the tools I reach for, and one trade-off I still live with.

## The core loop

Every agent workflow I build follows the same five-node graph:

1. **Plan**: The model receives the user input and a list of available tools. It outputs a single next step, not a full solution.
2. **Act**: The system executes that step using a tool wrapper. The wrapper enforces a timeout—usually 10 seconds—and captures the raw output or error.
3. **Observe**: A second, smaller model call summarizes the tool output into a structured observation. This prevents the main agent from drowning in raw JSON or HTML.
4. **Reflect**: The agent compares the observation against the goal. If the goal is met, it terminates. If not, it writes a revised plan.
5. **Checkpoint**: The full state—plan history, observations, and thread ID—is written to durable storage before the next iteration.

I cap the loop at four iterations. If the agent has not resolved the task after four plan-act-observe cycles, it hands off to a human queue or returns a structured failure message. Without that cap, a misconfigured tool can burn through an hour of API calls in minutes.

## Tools and stack

- **Orchestration**: LangGraph. I model the workflow as a directed graph with conditional edges. The graph persists state in PostgreSQL using the built-in checkpointer, so if the process crashes mid-run, I can resume from the exact node that failed.
- **Language model**: Any model that supports tool calling and JSON mode. I keep the planner model separate from the observation model. The planner uses a larger context window; the observation model runs on a cheaper, faster endpoint because it only summarizes tool output.
- **Tool sandbox**: Docker containers with no network access by default. Each tool gets a read-only filesystem and a 64 MB memory limit. If a tool needs external API access, I inject credentials through environment variables at runtime, never hardcoded in the agent prompt.
- **Queue and rate limiting**: Redis. I track calls per tool per thread_id. If a single thread hits 20 calls to the same tool, the graph routes to an escalation node instead of continuing.

## A concrete example

I run a workflow that processes incoming support tickets. The input is a plain-text ticket and a customer ID.

- **Node 1**: Classify the ticket into one of five categories using few-shot examples embedded in the system prompt.
- **Node 2**: If the category is billing, query the internal invoices API. If it is technical, search a vector index of documentation.
- **Node 3**: Draft a response. The prompt includes the ticket text, the tool output, and the company’s tone guidelines.
- **Node 4**: Verify. A separate model call checks the draft against the tool output for hallucinated facts—specifically, dollar amounts, dates, and policy claims. It returns a pass or fail with a reason.
- **Node 5**: If pass, push to the helpdesk API. If fail, rewrite the draft once. If the rewrite also fails, mark for manual review.

Typical run time is 12 to 18 seconds

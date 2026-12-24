# AI agent workflows

# Building AI Agent Workflows That Execute Without Babysitting

I started building agent workflows because I was tired of writing the same glue code between a language model and an API. The first version looped forever trying to fix a JSON parse error and burned through $14 in tokens before I killed it. That taught me the difference between a chatbot and a workflow: a workflow needs boundaries.

## What an Agent Workflow Actually Is

An agent workflow is a loop where a model decides which tool to call, runs it, reads the output, and decides again. Unlike a linear prompt chain, the model controls the sequence. The loop continues until a completion condition is met or a hard limit is reached.

The core cycle looks like this:

1. **Plan**: The model receives a goal and selects a tool.
2. **Act**: The system executes the tool and captures the result.
3. **Observe**: The result is fed back to the model as context.
4. **Decide**: The model either calls another tool or returns a final answer.

## The Stack I Use

I keep the stack boring so I can debug it at 2 a.m.

- **Orchestration**: LangChain or CrewAI. LangChain gives me granular control over the agent loop; CrewAI is faster when I need multiple agents with defined roles.
- **Language model**: A frontier reasoning model with tool-calling support. I do not fine-tune for this; I rely on system prompts and few-shot examples.
- **Short-term memory**: Redis. I store the last ten turns of a session so the agent does not forget what it just did.
- **Long-term memory**: Chroma or Pinecone. I index past successful runs and retrieve them when a new task looks similar.
- **Execution environment**: Python inside a Docker container with no network access to internal services unless explicitly allow-listed.

## A Repeatable Workflow Structure

Every agent workflow I ship follows the same skeleton.

### Step 1: Define the goal in one sentence

Vague goals produce infinite loops. I write goals like "Extract invoice numbers from the last three PDFs and upload them to the accounting spreadsheet" rather than "Help me with accounting."

### Step 2: Inventory the tools

I list every tool the agent is allowed to call, with exact input and output schemas. Examples:

- `read_file(path: string) -> string`
- `query_database(sql: string) -> list[dict]`
- `send_email(to: string, body: string) -> boolean`
- `calculate(expression: string) -> number`

Each tool returns either data or a structured error. Never raw exceptions.

### Step 3: Set hard guardrails

I enforce three limits on every run:

- **Max iterations**: 10. If the agent has not finished in ten tool calls, it stops and returns a partial result.
- **Timeout per tool**: 30 seconds. A hung API call should not hang the agent.
- **Cost ceiling**: $2 per task. I track token usage and abort if the projection exceeds the limit.

These numbers are not arbitrary. Ten iterations is enough for most multi-step research or data tasks, and $2 keeps experiments affordable.

### Step 4: Add a human-in-the-loop gate

Destructive actions—deleting records, sending emails, writing to production databases—require explicit approval. The agent proposes the action, pauses, and waits for a human to confirm. I store the pending action in Redis with a 15-minute expiry.

### Step 5: Log everything

I log the goal, every tool call, every observation, and the final outcome. When an agent fails, I replay the log to find the exact turn where it chose the wrong tool. Without logs, debugging an agent is guesswork.

## A Concrete Example

I built a workflow to triage support tickets.

# AI agent workflows

# My Rules for Building AI Agent Workflows That Run Without Supervision

The first agent I deployed to process support tickets refunded a customer three times for the same order. It had access to a refund tool, a customer database, and a policy document. The logic looked correct on paper, but in practice the agent kept re-evaluating the ticket after each tool call, concluded the refund hadn't gone through, and fired the tool again. I learned that an agent workflow is not just a prompt with tools attached. It is a controlled loop with hard boundaries, or it is a liability.

Here is how I build agent workflows now, the specific tools I use, and where they still break down.

## What I mean by an agent workflow

To me, an agent workflow is a loop where a model decides which function to call, executes that function, reads the output, and decides again until a goal state is reached or a limit is hit. It differs from a standard chain because the model, not a hardcoded script, determines the order of operations.

I run these workflows for lead enrichment, invoice reconciliation, and support ticket triage. In each case, the agent has read access to some systems and write access to others, but it never decides write access on its own.

## The stack I use

I write these in Python. My core dependencies are:

- **OpenAI or Anthropic API** for the model layer
- **Pydantic** for strict input/output schemas on every tool
- **Redis** for short-term state between loop iterations
- **PostgreSQL** for audit logs of every tool call and decision
- **LangGraph or CrewAI** for orchestration, though I have also built the loop from scratch when the abstraction hid too much failure detail

I set the model temperature to 0.1 for tool selection and 0.7 for drafting text. I cap each workflow at five tool-calling iterations. I set a hard dollar cap per run so a runaway loop cannot burn through the account balance.

## The structure I follow

### Step 1: Define the goal state, not just the task

Before writing code, I write down what "done" looks like in machine-checkable terms. For a support ticket, done means either a refund was issued with a transaction ID, or a rejection reason was saved to the ticket, or the ticket was escalated to a human with a summary attached. If I cannot express the goal as a boolean or a structured object, I do not build the agent.

### Step 2: Wrap every tool in a strict schema

Every tool the agent can call gets a Pydantic model. A refund tool might look like this:

```python
class RefundInput(BaseModel):
    order_id: str
    amount: float
    reason: str
    idempotency_key: str
```

The idempotency key prevents duplicate charges if the agent retries. I never pass raw strings to a tool that writes to a database. The model must output valid JSON that matches the schema, or the loop catches the validation error and asks the model to try again.

### Step 3: Build the observe-decide-act loop

The core loop looks like this in pseudocode:

1. Load conversation history and current state from Redis.
2. Ask the model: given the goal and available tools, what is the next action?
3. Parse the model's response into a tool call or a final answer.
4. If it is a tool call, validate arguments, execute the tool, and record the result.
5. Append the tool result to the context and return to step 2.
6. Stop when the goal is met, when the iteration limit is reached, or when the model returns a final answer.

I add a 30-second timeout per tool call. If a tool hangs, the agent fails that iteration

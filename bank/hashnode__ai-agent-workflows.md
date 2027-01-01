# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Pattern

The first time I chained an LLM to a SQL database, it invented a column name and deleted a test row. That mistake taught me that an agent is not just a chatbot with tools; it is a state machine that happens to use language to make decisions.

I define an AI agent workflow as a directed graph where a model selects a tool, executes it, observes the result, and decides whether to continue or stop. The LLM is the router, not the worker.

Here is the pattern I use, the stack I run it on, and the one trade-off I accept.

## The Core Loop

Every workflow I build follows the same five nodes:

1. **Trigger**: An event starts the graph. It can be an inbound email, a webhook, or a manual button press.
2. **Plan**: The model reads the input and writes a short plan in structured text: which tool to call, with what arguments, and what success looks like.
3. **Execute**: The system calls the tool and captures the raw output.
4. **Verify**: A second, smaller prompt checks whether the output matches the success criteria. If not, it routes back to Plan with the error attached.
5. **Terminate**: The graph ends when the goal state is reached, when a human approves the result, or when the loop cap is hit.

I set the loop cap at five iterations. Without it, a misconfigured agent can burn through a token budget in minutes while chasing its own tail.

## My Current Stack

I run these workflows in Python using LangGraph for orchestration, OpenAI-compatible APIs for the model layer, and Postgres for state persistence. For vector memory I use Pinecone, though any vector store works.

Specific configuration details I have found stable:

- **Planner model**: A reasoning-capable model with tool-calling support, temperature set to 0.2.
- **Verifier model**: A smaller, faster model, temperature set to 0.
- **Retries**: Three attempts with exponential backoff before the graph hands off to a human queue.
- **Context window**: I treat the context limit as a hard boundary and summarize older turns before they fill 70 percent of the window.

I avoid putting secret keys or customer PII in the planner prompt. The model only sees schemas and redacted examples.

## A Concrete Example

I recently built a workflow to triage support tickets. Here is the step-by-step:

1. **Ingest**: A ticket arrives via webhook. The system extracts the subject, body, and customer tier.
2. **Classify**: The planner model reads the ticket and selects one of three tools: `refund_lookup`, `escalate_to_engineering`, or `send_standard_reply`.
3. **Execute**: If `refund_lookup` is chosen, the system queries the orders database using the customer email found in the ticket.
4. **Verify**: The verifier checks that the returned order status matches the customer's claim. If the database returns nothing, it routes back to the planner with the message "no order found; ask for order number."
5. **Respond**: Once verification passes, the system drafts a reply and either sends it automatically for low-tier customers or queues it for approval for high-tier customers.

The entire graph is version-controlled. Each node logs its input and output to Postgres so I can replay any failed run.

## The Honest Limitation

The trade-off I accept is non-determinism. Give the same ticket to the same graph twice, and the model may choose a different tool order or phrase the verification differently. That makes regression testing difficult. I cannot write a traditional unit test that asserts a fixed output. Instead, I run each workflow against a golden dataset of fifty historical tickets and measure whether the final state

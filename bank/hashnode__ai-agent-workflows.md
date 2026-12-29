# AI agent workflows

# How I Design AI Agent Workflows

I spend most of my time wiring large language models into pipelines that actually finish. An agent workflow is not a chatbot with a fancy system prompt. It is a loop where a model inspects a goal, chooses a tool, reads the result, and decides whether to act again or stop. I use this pattern for ticket triage, report assembly, and data cleanup. The difference between a demo and something I trust in production is the structure around the model, not the model itself.

## The Anatomy I Use

Every agent workflow I build has five layers:

1. **Orchestration** – a state machine or graph that tracks what step we are on. I use LangGraph or CrewAI depending on whether I need fine-grained control or faster assembly.
2. **Model interface** – an API-backed LLM with structured output. I force JSON mode so downstream steps never break on free-form text.
3. **Tool layer** – discrete functions the agent can call. Examples: query a SQL database, send an email, fetch a page, run a calculation.
4. **Memory** – short-term context for the current turn and long-term storage in a vector database for facts that outlive one conversation.
5. **Guardrails** – step limits, timeouts, and human approval gates so the agent cannot run forever or spend unbounded budget.

## A Concrete Workflow: Ticket Triage

Here is the exact sequence I use for routing support tickets:

- **Step 1: Classify.** The model reads the ticket and outputs one of five categories plus a confidence score.
- **Step 2: Retrieve.** If confidence is below 0.8, the agent searches past tickets in a vector store for similar cases and appends the top three matches to the prompt.
- **Step 3: Decide.** The model picks a destination team or requests more information from the customer.
- **Step 4: Act.** If the destination is clear, the agent writes the ticket to the routing table and sends a confirmation. If not, it drafts a follow-up email and waits for a human reply.
- **Step 5: Log.** Every decision, tool call, and latency number gets written to a trace table for later review.

I cap the loop at five iterations. If the agent has not reached a terminal state by then, it escalates to a human. This single rule has prevented more runaway loops than any prompt engineering trick.

## Tools and Configuration

I default to these settings unless a task demands otherwise:

- **Temperature:** 0.2 for routing and extraction, 0.7 for drafting customer-facing text.
- **Max tokens:** 4000 for most reasoning steps.
- **Retry limit:** 3 attempts on tool failure before the workflow marks the step as blocked.
- **Timeout:** 30 seconds per tool call. Anything slower usually means an external dependency is down, not that the model needs more time.
- **Context window:** I trim older messages once the prompt approaches 70 percent of the model’s limit so retrieval does not crowd out the current task.

Specific tools I wire in repeatedly: PostgreSQL for structured data, Weaviate for semantic search, Redis for short-term state, and SendGrid for outgoing messages. The stack matters less than keeping each tool idempotent so retrying a step does not create duplicate records.

## Evaluation

I do not ship an agent workflow until I have run it against at least 100 labeled examples. I track three metrics:

- **Task completion rate:** percentage of runs that reach a terminal state without human escalation.
- **Tool accuracy:** percentage of tool calls that receive valid arguments on the first try.
- **Cost per run:** total tokens multiplied by the model’s price, plus any third-party API fees.

If completion is below 90 percent, I

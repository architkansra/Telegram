# AI agent workflows

# Building Stable AI Agent Workflows: A Step-by-Step Framework

I once built an agent that burned through $47 in API fees before I realized it was stuck in a loop. It kept calling the same search tool, rewriting the same paragraph, and ignoring every stop condition I had written. The fix was not a smarter model. It was a stricter workflow.

AI agents are powerful because they can reason, act, and correct themselves. But without guardrails, they become expensive black boxes. Over the last few projects, I have settled on a repeatable pattern for building agent workflows that stay predictable, observable, and cheap enough to run in production.

Here is the framework I use.

## What I mean by an agent workflow

An agent workflow is a loop where a large language model decides which tool to call, executes that tool, observes the result, and repeats until a goal is met. The model is the brain. The tools are the hands. The workflow is the skeleton that keeps them from flailing.

The components I always include:

- **Goal schema**: A strict JSON structure defining what "done" looks like.
- **Tool set**: Three to five specific functions the agent can call. More than five and the model starts hallucinating parameters.
- **Memory**: Short-term context for the current turn, plus long-term storage for facts it needs to remember across runs.
- **Guardrails**: Maximum iteration count, timeout per tool call, and a human-in-the-loop checkpoint for destructive actions.
- **Observability**: A log of every prompt, tool call, and token spent.

## My default stack

I build most of these in Python because the tooling is mature and the community examples are easy to adapt. My typical stack looks like this:

- **Orchestration**: LangGraph or CrewAI for defining nodes and edges. LangGraph gives me explicit control over state; CrewAI is faster when I need role-based agents (researcher, writer, reviewer) without wiring every edge by hand.
- **LLM**: A model with strong function-calling support. I usually start with GPT-4 or Claude 3 Opus for complex reasoning, then switch to a smaller, cheaper model for simple extraction tasks once the prompt is stable.
- **Vector memory**: Pinecone or Weaviate for long-term facts. I store summarized conversation turns and user preferences there, keyed by user ID.
- **Task queue**: Redis or RabbitMQ if the agent needs to run asynchronously. Synchronous HTTP requests time out too often when a tool calls an external API.
- **Logging**: LangSmith or custom Structlog output. I need to replay any failed run exactly as it happened.

## The workflow I follow

### Step 1: Define the output schema first

Before I write a single tool, I write the JSON schema the agent must return. If the goal is to write a research brief, the schema might look like this:

```json
{
  "topic": "string",
  "sources": [{"url": "string", "title": "string"}],
  "summary": "string (max 800 words)",
  "confidence_score": "number between 0 and 1",
  "needs_human_review": "boolean"
}
```

The agent is not allowed to finish until it produces valid JSON matching this schema. I validate it with Pydantic in Python. If the model returns invalid JSON, I retry up to two times before escalating to a human.

### Step 2: Limit the tool set

I give the agent exactly four tools for most jobs:

1. `search_web(query)` — returns top three results with snippets.
2. `fetch_page(url)` — returns cleaned text, max 4000 tokens.
3. `save_to_database(record)` — writes to Postgres.
4. `ask

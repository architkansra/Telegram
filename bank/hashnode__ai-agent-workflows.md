# AI agent workflows

# Building Reliable AI Agent Workflows: My Stack and Process

I stopped treating large language models as chatbots and started treating them as workers. The difference is a workflow: a sequence of calls with checks, retries, and handoffs between agents instead of a single prompt and a prayer.

Here is how I build them, what breaks, and what I would do if I were starting over.

## The tools I use

My stack is intentionally boring so I can debug it at 2 a.m. without guessing.

- **Orchestration:** LangGraph or CrewAI, depending on whether I need rigid state machines (LangGraph) or role-based collaboration (CrewAI).
- **Language models:** I route tasks by cost and capability. Classification and extraction go to a smaller, cheaper model. Synthesis and reasoning go to a larger model.
- **Vector storage:** PostgreSQL with pgvector for document retrieval, because I already operate Postgres for other services and do not want another database to patch.
- **Triggers and scheduling:** n8n self-hosted. It handles webhooks, cron triggers, and the glue between my agents and external APIs.
- **Observability:** LangSmith or LangFuse for tracing token usage, latency, and failures across agent hops.

## A concrete workflow: research, draft, review, publish

I run a content pipeline that moves from a raw topic to a reviewed draft without me writing the first paragraph. It looks like this:

1. **Ingestion agent.** Receives a topic and a target audience. It searches my internal knowledge base using vector similarity and pulls the five most relevant documents. If similarity scores fall below 0.7, it flags the topic as low-confidence and stops.
2. **Outline agent.** Reads the retrieved documents and produces a structured outline with section headings and required citations. Temperature is set to 0.2. Max tokens: 1,500.
3. **Draft agent.** Writes section by section, not all at once. It references the outline and pulls fresh context for each section. I cap this at 4,000 tokens per section to prevent context drift.
4. **Review agent.** Checks the draft against three rules: no unsupported claims, no placeholder text, and citation format matches my style guide. It returns a pass/fail score and a list of fixes.
5. **Revision agent.** If the review agent fails, the revision agent rewrites only the flagged sections. I allow a maximum of three revision loops. After that, the workflow pauses for human review.

Total cost per article runs between $0.12 and $0.45 depending on length and model routing. Total wall-clock time is usually under eight minutes.

## State management and memory

Agents forget unless you give them memory. I persist state in a SQLite database for local development and PostgreSQL in production. Each workflow run gets a unique run ID. Every agent call writes its input, output, token count, and timestamp to that run record.

This matters because agent workflows are non-deterministic. The same input can produce a different outline on Tuesday than it did on Monday. Without persisted state, you cannot reproduce a failure or audit why an agent made a specific decision.

I also use checkpoints. If the draft agent times out after two minutes, the workflow resumes from the last successful step instead of restarting from ingestion.

## Human-in-the-loop gates

Full automation is a trap for anything customer-facing. I build approval gates into critical workflows:

- The review agent must pass before the draft moves to publishing.
- Any financial action (sending an invoice, charging a card) requires a manual approval button in my dashboard.
- If an agent hits the same error three times in a row, the workflow pauses and sends me an alert instead of retrying forever.

These gates add

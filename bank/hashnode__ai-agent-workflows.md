# AI agent workflows

# Building AI Agent Workflows That Finish What They Start

I treat an AI agent workflow as a loop, not a chatbot. A chatbot answers and stops. An agent keeps working until a condition is met or a hard limit is hit. Over several builds, I have settled on a four-step loop: plan, act, observe, reflect. Here is how I implement it, the tools I use, and where it breaks.

## The core loop

Every agent I build runs through the same cycle:

1. **Plan**: The model decides the next action and writes it to a scratchpad.
2. **Act**: The system executes that action using a tool.
3. **Observe**: The tool output is captured and appended to the context.
4. **Reflect**: The model reviews the result and decides whether to continue, revise, or stop.

I cap the loop at five iterations per task. If the agent has not produced a final answer by then, it returns what it has and flags the task for review. This prevents runaway token usage and infinite loops.

## Tools I use

I keep the stack small so the failure surface stays small:

- **Orchestration**: LangGraph or CrewAI for defining nodes and edges. I prefer graph-based frameworks over linear chains because agents often need to branch backward.
- **LLM**: One model for planning (lower temperature, usually 0.2) and one for execution (temperature 0). Mixing models keeps costs predictable.
- **Memory**: A vector store such as Pinecone or pgvector for retrieving relevant documents. I limit retrieval to the top five chunks per query.
- **Glue**: n8n or a lightweight Python service to connect APIs. I avoid no-code-only platforms when the workflow requires conditional branching based on tool output.
- **Tools**: HTTP requests, database queries, file reads, and search APIs. Each tool is wrapped with a strict schema so the model cannot invent parameters.

## A concrete example

I recently built a research assistant that accepts a topic, finds sources, summarizes them, and drafts a briefing. The workflow looks like this:

- **Node 1**: Planner takes the topic and outputs three search queries.
- **Node 2**: Search tool runs the queries in parallel and returns URLs.
- **Node 3**: Fetcher downloads the pages and extracts text.
- **Node 4**: Summarizer reduces each page to 150 words or fewer.
- **Node 5**: Drafting model combines summaries into a briefing with citations.
- **Guardrail**: If any fetch returns an error, the agent retries once with exponential backoff, then skips that source and continues.

The final output is a markdown file with a confidence score. If the score is below 0.7, a human reviews it before publication.

## Guardrails that matter

Without boundaries, agents drift. I enforce three rules on every workflow:

- **Timeout**: Each tool call has a 30-second limit. Longer calls fail and trigger a retry.
- **Retry cap**: Maximum two retries per tool failure. After that, the agent moves on or halts.
- **Human-in-the-loop**: Any action that writes to a database, sends an email, or deletes a file requires explicit approval. The agent proposes; the human confirms.

## The honest trade-off

The biggest limitation is non-determinism. The same input can produce a different plan on different runs, which makes debugging frustrating. You cannot unit-test an agent the way you test a function. I mitigate this by logging every step, pinning model versions where possible, and treating the agent as a draftsman rather than an authority. It produces candidates; a person or a strict validator makes the final call.

If you need absolute reproducibility, an agent workflow is the wrong tool. If you need a system that can handle

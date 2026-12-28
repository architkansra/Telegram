# AI agent workflows

# Building AI Agent Workflows That Run Without Babysitting

The first agent I built sent the same email to a client three times in one hour. It had no memory of what it had already done, no cap on retries, and no way for me to stop it mid-loop. I learned that an agent is not just a prompt with a fancy name. It is a state machine that happens to use a language model for decision-making.

Here is how I structure agent workflows now, the tools I use, and where they still break down.

## What I mean by an agent workflow

To me, an agent workflow is a loop with four parts:

1. **Plan**: The model decides what to do next based on the current state.
2. **Act**: It calls a tool—search, database write, email send, code execution.
3. **Observe**: It reads the tool output and updates its memory.
4. **Reflect**: It decides whether the goal is met, whether to try a different tool, or whether to hand off to a human.

If any of those steps is missing, you do not have an agent. You have a script that occasionally hallucinates.

## The stack I use

I keep the stack boring so I can debug it at 2 a.m.

- **Orchestration**: LangGraph or CrewAI. I prefer LangGraph when I need explicit control over state transitions and cycles. CrewAI works well when I want role-based agents with less boilerplate.
- **LLM access**: A provider with function-calling and structured output. I set `temperature` to `0` for tool-selection steps and `0.7` only for creative writing steps.
- **Memory**: A vector store (Pinecone or pgvector) for long-term context, plus a simple SQLite table for short-term conversation state.
- **Scheduling and triggers**: n8n or Temporal. I use n8n for webhook-triggered workflows and Temporal when I need durable execution across retries and timeouts.
- **Observability**: LangSmith or Helicone. I trace every tool call so I can see exactly where the agent went off the rails.

## A concrete workflow: research and draft

This is a workflow I run weekly. It takes a topic, finds source material, summarizes it, and drafts a newsletter outline.

**Step 1: Parse the request**
Input: a topic string. Output: a structured plan with three sub-queries. I limit this step to one LLM call with a hard token cap of 500.

**Step 2: Search and retrieve**
For each sub-query, the agent calls a search tool. I run these in parallel but cap concurrency at three to avoid rate limits. Each search returns the top five results. I store URLs and snippets in the vector store.

**Step 3: Read and extract**
The agent opens the three most promising pages (based on a relevance score from the vector store) and extracts key facts. I use a headless browser tool with a 15-second timeout per page. If a page does not load, the agent skips it and logs a warning rather than crashing.

**Step 4: Draft and critique**
One agent writes the outline. A second agent, prompted as an editor, reviews it and returns a list of required changes. If the editor finds more than two issues, the writer revises. I cap revision cycles at three. After that, the workflow pauses for human review.

**Step 5: Publish**
The final draft goes to a content management system via API. I require a manual approval click before the API call fires.

Total cost per run: roughly $0.40 to $0.80 in LLM tokens, depending on source length. Total runtime: four to eight minutes.

## Guardrails I never skip

- **

# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Guide

The first time I let an AI agent rewrite my documentation, it deleted three sections and invented a configuration flag that did not exist. It ran for forty seconds, cost three cents, and looked confident the entire time. That failure taught me the difference between prompting a model and running an agent workflow.

A prompt is a single turn. An agent workflow is a loop: the model plans a step, calls a tool, reads the result, and decides what to do next. I have used this pattern to process incoming support tickets, enrich lead records, and sync data between a CRM and a knowledge base. Below is the stack and the step-by-step structure I use.

## The core loop I run

Every agent workflow I build follows four stages:

1. **Plan**: The model receives a goal and available tools, then outputs the next action.
2. **Act**: The system executes that action using an API, database query, or script.
3. **Observe**: The result comes back as structured text or JSON.
4. **Reflect**: The model decides whether the goal is complete, needs another tool call, or requires human review.

I keep the loop bounded. My agents get a maximum of five iterations per task. Without a cap, a model can spin on a self-created error and burn through tokens indefinitely.

## A concrete workflow I operate

I run a document ingestion agent that watches a folder, extracts text, summarizes it, tags it, and writes it to a vector database.

**Stack**: Python, LangGraph, OpenAI GPT-4, Chroma, Slack webhooks.

**Steps**:
1. **Trigger**: A file lands in the watched directory.
2. **Extract**: A Python script pulls text from PDFs or Markdown.
3. **Plan**: The agent chooses which metadata fields to generate (summary, tags, category).
4. **Embed**: The text and metadata are converted into vectors using OpenAI’s embedding model.
5. **Store**: Vectors and source text are written to Chroma.
6. **Verify**: A second model pass checks the summary against the source text for hallucinations. If confidence falls below 0.8, the document is routed to a Slack channel for human review.

**Numbers from production use**:
- Average run time: 12 seconds per document.
- Cost: roughly $0.04 per document at current token pricing.
- Tagging accuracy: about 85% against my manual spot checks.
- Human escalation rate: roughly 12% of documents.

## Tools I actually reach for

I do not build everything from scratch. My default stack depends on the complexity of the task:

- **Simple linear pipelines**: n8n or Make with an OpenAI node. Good when the steps never branch.
- **Multi-agent coordination**: CrewAI or AutoGen. I use these when I need one agent to write and another to review.
- **Stateful loops with branching logic**: LangGraph. This is my choice when an agent must retry, skip steps, or wait for an external API response.
- **Vector storage**: Chroma for local prototyping, Weaviate or Pinecone when the dataset grows beyond a few thousand documents.
- **Observability**: LangSmith or custom logging to JSON files. I log every tool input and output so I can replay a failed run.

## The honest limitation

The biggest trade-off is debugging time. A deterministic script fails at a clear line number. An agent workflow can fail because the model chose the wrong tool, passed a malformed argument, or misinterpreted a successful result as a failure. When a chain has six tool calls, tracing where the logic broke often takes longer than writing the code itself. I spend roughly 40 percent of my maintenance time reading execution logs instead of adding new features.

## When to use this

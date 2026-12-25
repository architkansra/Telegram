# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I built my first AI agent workflow to summarize long-form technical documents. It cost $380 in API calls and produced three paragraphs I could actually use. The problem was not the model; it was the lack of structure. I had given one prompt too much responsibility and no way to recover when it hallucinated a source.

Since then, I have moved away from monolithic prompts and toward agent workflows: small, specialized agents connected by explicit handoffs. Each agent does one job, returns structured output, and passes control to the next. Below is the pattern I use, the tools I rely on, and the trade-off I accept every time I deploy one.

## What I mean by an agent workflow

An agent workflow is not a single chatbot. It is a directed graph where nodes are agents or tools, and edges are conditional transitions. A user request enters at one end, moves through validation, execution, and review, and only exits when a success criterion is met.

In practice, that means:

- One agent parses the input and classifies the intent.
- A second agent retrieves context from a vector database.
- A third agent drafts the response using that context.
- A fourth agent checks the draft against the retrieved sources.
- If the checker fails, the workflow loops back to the drafter with specific feedback.

## The stack I use

I run this on a combination of open-source orchestration and managed APIs:

- **Orchestration:** LangGraph for defining stateful graphs and retry loops.
- **Reasoning models:** OpenAI GPT-4o for drafting, Anthrop

# AI agent workflows

# Building AI Agent Workflows That Run Without Babysitting

My first autonomous agent cost me $23 in API fees because it got stuck in a loop, calling the same web search tool eight times before I killed the process. It was supposed to research a list of prospects and write outreach emails. Instead, it kept "refining" its search query because the output never looked "complete enough" to its own satisfaction.

That failure taught me the most important rule of agent workflows: an agent is only as reliable as the guardrails around it. Since then, I have built and maintained several agent systems that process support tickets, enrich sales leads, and monitor code repositories. They run unattended for weeks because I treat them like state machines, not magic chatbots.

## What I mean by an agent workflow

To me, an agent workflow is a loop where a large language model decides which tool to call, reads the result, and decides what to do next. Unlike a standard prompt chain, the path is not fixed. The model might call a search tool, then a calculator, then a database lookup, depending on what it finds.

The components I always include are:

- **Trigger**: an event that starts the run (webhook, schedule, new email, new GitHub issue).
- **State**: a shared object that carries context between steps so the agent does not forget what it already did.
- **Tools**: functions the agent can invoke, such as searching the web, querying a database, or sending a Slack message.
- **Orchestrator**: the logic that manages the loop, enforces limits, and routes execution.
- **Exit condition**: a hard stop based on task completion, iteration count, or time elapsed.

Without an exit condition, you do not have a workflow. You have an expensive infinite loop.

## The stack I use

I have settled on a small, repeatable stack:

- **LangGraph** (Python) for orchestration. It lets me define nodes and edges, including cycles, so an agent can revisit a step if the result is insufficient.
- **OpenAI GPT-4 or Claude** as the reasoning model. I pick based on the task: GPT-4 for complex tool selection, Claude for long-context document review.
- **Pinecone** for long-term memory. When an agent needs to remember facts across separate runs, I store embeddings there and retrieve them at the start of a new workflow.
- **n8n** for triggers and glue. It handles webhooks, cron schedules, and HTTP requests to external APIs without me writing boilerplate.
- **Slack API and Gmail API** as action tools. These are the most common ways my agents actually do something in the world.

I write the agent logic in Python and deploy it as a container. n8n sends the initial payload, the agent does its work, and the result gets written to a database or posted to a channel.

## A workflow I actually run

Here is a concrete example: an inbound lead research agent.

1. A prospect submits a form on a website. n8n catches the webhook and passes the name, email, and company domain to the agent.
2. The agent calls a search tool to find the company’s website and recent news. It writes the findings into the shared state.
3. It calls an enrichment tool to estimate company size and industry.
4. Based on those facts, it scores the lead from 1 to 10 using a rubric I defined in the system prompt.
5. If the score is 8 or higher, it drafts a personalized outreach email and posts it to a Slack channel for a human to approve and send. If the score is 4 or lower, it logs the lead to a spreadsheet and closes. Anything in between gets flagged for manual review.

The whole run takes about 4

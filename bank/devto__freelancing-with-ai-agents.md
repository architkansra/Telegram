# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I used to spend roughly six hours each week on freelance admin: writing proposals, researching clients, chasing invoices, and scheduling calls. After I started using AI agents, that dropped to about forty-five minutes. I still do the actual client work myself, but the agents handle the surrounding operations.

## What I mean by an AI agent

An AI agent, in my setup, is not just a chat window. It is a scripted workflow that can call an API, read a spreadsheet, write a draft, and hand the result back to me for review. I use a mix of no-code orchestration and lightweight Python scripts wrapped around large language models.

## My stack

- **LLM provider:** Anthropic or OpenAI API, depending on the task
- **Orchestration:** CrewAI or LangChain for multi-agent sequences; Make.com for glue between apps
- **Data:** Airtable for client

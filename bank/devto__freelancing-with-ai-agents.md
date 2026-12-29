# Freelancing with AI agents

# Freelancing With AI Agents: My Setup and the Trade-Offs

My first client project with an AI agent was a website rebuild for a local bakery. I charged $3,000 and spent about 40 hours on it. The client paid on time, but I spent half of those hours writing status emails, scheduling check-ins, and copying feedback from Slack into my task board. That administrative drag is what pushed me to build an agent layer around my freelance work.

Here is how I use AI agents in my freelance business, what I pay for them, and where they still fall short.

## What I mean by an AI agent

I do not mean a chatbot you talk to in a sidebar. I mean a program that can take a goal, break it into steps, use tools to act on those steps, and report back without me clicking through every turn.

In my setup, an agent is a combination of:

- A large language model for reasoning
- A workflow tool to connect apps
- A permission boundary so it cannot spend money or send messages without my approval

## My current stack

I keep the stack small because every new tool adds maintenance. These are the tools I actually pay for and use:

- **CrewAI** for orchestrating multi-step tasks like client onboarding
- **n8n** for connecting email, calendar, and my project board
- **Cursor** for code-generation agents during client development work
- **Notion** as the source of truth for client records
- **Stripe** for invoicing, triggered by the agent once a milestone is marked complete

My total monthly spend on agent-related tooling is around $89. That is less than one hour of my freelance rate, so the break-even point is low.

## How I use agents in client work

### Client intake and scheduling

When a new inquiry hits my contact form, an n8n workflow captures the details and sends them to a CrewAI agent. The agent drafts a discovery email, proposes three meeting times based on my calendar, and logs everything in Notion.

I review the draft before it goes out. The agent saves me roughly 20 minutes per lead, and more importantly, it means no inquiry sits unanswered for more than a few hours.

### Status updates during a project

Every Friday, an agent pulls the week’s completed tasks from Notion, summarizes them in plain language, and drafts a status email to the client. I edit it if needed and hit send.

This one habit has reduced “Where are we with the project?” emails from clients by about 70 percent. Clients feel informed without me spending Monday mornings writing updates.

### Code scaffolding and review drafts

When I start a feature for a client, I use Cursor’s agent mode to generate the initial file structure and write unit tests based on my existing code style. I do not let it push to production. I review every file, run the test suite, and deploy manually.

Using the agent this way cuts the scaffolding phase from about four hours to roughly one hour per feature. The time I save goes into edge-case testing and client communication, not into taking on more billable hours.

## The honest trade-off

Agents are not autonomous employees. They are junior assistants who work fast but occasionally hallucinate details, misread tone, or forget context from two steps ago.

The biggest limitation is that I still have to review everything an agent produces before it reaches a client. If I skip that review, I risk sending a status update that says a feature is done when it is only in staging, or an invoice for the wrong amount. The time I save on drafting is partially offset by the time I spend auditing.

For small, one-off jobs under $500, building and maintaining an agent workflow often costs more than just doing the task manually

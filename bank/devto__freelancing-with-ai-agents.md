# Freelancing with AI agents

# How I Freelance by Building AI Agent Workflows

The first client I billed for an AI agent was an e-commerce shop that needed someone to read incoming order emails, check inventory, and draft shipping replies. I did not sell them "AI." I sold them a workflow that handled roughly 80 percent of those messages without a human touching the inbox. They paid a flat build fee plus a monthly retainer, and I have repeated that model with several clients since.

Here is how I structure the work, what I charge, and where the system breaks down.

## What I actually sell

Small businesses do not want to manage prompts or monitor token usage. They want a task removed from their plate. I position myself as someone who builds and maintains autonomous agents that connect to the tools they already use.

Common scopes I have delivered:

* Lead qualification: an agent reads web-form submissions, enriches them with public data, scores them, and posts qualified leads to a CRM.
* Invoice processing: an agent watches a shared inbox, extracts line items from PDFs, matches them to purchase orders, and flags exceptions for review.
* Content distribution: an agent takes an approved blog post, rewrites it for three social platforms, schedules the posts, and logs engagement.

I do not promise full autonomy. I promise a defined outcome with human checkpoints.

## My stack

I keep the stack boring and replaceable. If a client wants to hire someone else six months from now, they should be able to.

* **Orchestration:** LangGraph or CrewAI, depending on whether the workflow is deterministic or needs more open-ended reasoning.
* **Memory/state:** Supabase or Airtable for storing conversation history, job status, and client-specific rules.
* **Connectors:** Gmail API, Slack API, and webhooks through n8n or Make for gluing legacy apps together.
* **LLM provider:** I route different tasks to different models. Complex reasoning goes to a larger model; simple extraction goes to a smaller, cheaper one.
* **Deployment:** A small VPS running Docker, or a serverless function if the client prefers managed infrastructure.

I write the core logic in Python. I avoid no-code-only builders because clients eventually ask for edge cases that visual editors cannot handle.

## Pricing

I use two numbers: a project build fee and a monthly maintenance retainer.

* Build fee: typically between $2,500 and $6,000, depending on the number of integrations and the complexity of the decision logic.
* Monthly retainer: usually $400 to $900. This covers monitoring, prompt tuning, API fixes, and retraining when the client’s process changes.

If a client wants a one-time build with no retainer, I decline or charge significantly more upfront. Agents break when upstream APIs change, and I am not willing to debug someone else’s production workflow for free.

## My delivery process

1. **Discovery call.** I map the current manual process step by step. I ask who handles exceptions and what “done” looks like. If the client cannot describe the workflow without AI, I do not take the project.
2. **Paper prototype.** I draw the agent loop on paper: trigger, reasoning step, tool call, human checkpoint, output. I show the client where a human must approve before anything is sent.
3. **Sandbox build.** I build the agent against dummy data. I run it 50 times and record the failure rate. If it fails more than 10 percent of the time, I narrow the scope or add more validation steps.
4. **Pilot with human-in-the-loop.** For the first two weeks, every agent output goes to a human for approval before it reaches a customer or a database. This builds trust and surfaces edge cases.
5. **Handoff and documentation

# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I started using AI agents to handle the parts of freelancing that don't require my judgment. The goal wasn't to replace client work. It was to stop losing billable hours to admin, research, and follow-up.

An agent, in my setup, is an LLM connected to tools and given a specific goal. It can search the web, read my CRM, draft an email, and update a spreadsheet without me clicking every step.

## My stack

I use n8n for orchestration, Anthropic Claude for reasoning, Perplexity for web research, and Google Sheets as a lightweight database. My total monthly cost for this stack is under $60.

## Workflow 1: Client research before a discovery call

When a new lead books a call, my agent receives their website and LinkedIn URL. It pulls their tech stack, recent hires, and public pricing pages. It outputs a one-page brief with talking points and likely pain points.

I used to spend 90 minutes on this manually. The agent does it in about 10 minutes. I review the brief for five minutes and enter the call prepared.

## Workflow 2: First-draft proposals

I have an agent that reads my client intake form and writes the first draft of a proposal. It pulls in my standard rates, my portfolio case studies that match the project type, and a timeline template.

The output isn't ready to send. I rewrite the executive summary, adjust the scope, and add personal context. What used to take four hours now takes forty-five minutes.

## Workflow 3: Follow-up and invoicing

After a project ends, an agent checks my time-tracking data and generates an invoice draft in my accounting software. It also sends a polite follow-up email three days after delivery if the client hasn't replied.

This reduced my average payment wait time from fourteen days to seven days across my last ten projects.

## How to build your first agent

1. Pick one repetitive task that takes more than thirty minutes per week and uses structured data.
2. Connect a trigger, such as a new row in Google Sheets or a form submission, to an LLM through n8n or Make.
3. Write a prompt that defines the output format exactly. I use JSON for structured data and Markdown for emails.
4. Add a human review step before anything goes to a client. Never let an agent send unsupervised messages.
5. Run it for one month, measure the time saved, then expand to the next task.

## The honest trade-off

Agents save execution time but create maintenance overhead. When an API changes or an LLM output drifts, I spend hours debugging workflows instead of doing billable client work. For my first three agents, the setup and debugging time exceeded the time saved by about two to one. The payoff only appeared after month two.

If you are freelancing solo, start with one agent and treat it like a junior assistant that needs constant supervision, not an autopilot.

# Freelancing with AI agents

# How I Freelance Using AI Agents

I started using AI agents after I lost a client because I spent an entire weekend manually copying data from intake forms into a spreadsheet instead of doing the actual billable work. An agent is different from a simple chatbot: it is a language model connected to tools, given a goal, and allowed to decide which steps to take on its own until the task is done.

Here is the system I run, the numbers behind it, and the one trade-off I accept.

## My agent stack

I use n8n for orchestration, an OpenAI-compatible API for reasoning, Serper for web search, and Notion as the output database. I also connect Gmail and Google Calendar through API nodes so the agent can send drafts and schedule calls without me touching the inbox.

The total monthly cost for API tokens and platform subscriptions stays under $120, depending on volume.

## A typical freelance workflow

1. A potential client submits a project brief through a Typeform.
2. n8n receives the submission and triggers the agent.
3. The agent searches the client’s website and LinkedIn page using the search tool, then summarizes their business model and likely pain points.
4. It drafts a project proposal in Notion using my standard pricing tiers: $750 for a small audit, $2,200 for a full implementation, and $600 per month for ongoing maintenance.
5. The agent creates a draft email in Gmail with the proposal attached and a Calendly link for a discovery call.
6. I review the draft, make edits if needed, and hit send.

Before this setup, I spent about 45 minutes on research and proposal writing per lead. Now I spend five minutes reviewing what the agent produced. I can handle three times as many discovery calls without increasing my work hours.

## Pricing for client work

When I sell this as a service to other freelancers or small agencies, I charge a flat setup fee between $1,000 and $2,500 to build the agent workflow, plus $250 to $500 per month for maintenance and prompt tuning. I itemize the API costs separately so the client knows exactly what they are paying for infrastructure versus my labor.

## The honest limitation

Agents hallucinate. They will invent a client’s pricing page, misread a date, or forget a constraint halfway through a multi-step task. I never let an agent send a final message to a client or publish anything without my approval. The trade-off is simple: you gain speed, but you must keep a human in the loop for quality control. If you remove that oversight, you will eventually send something wrong to a paying customer.

## How to start

- Pick one repetitive freelance task that takes you under an hour but happens weekly. Lead research, invoice follow-up, and content reposting are good candidates.
- Map the task to a trigger (form submission, new email, calendar event) and a destination (spreadsheet, CRM, draft email).
- Build the agent with a visual workflow tool like n8n or Make, or write a Python script using LangChain if you prefer code.
- Give it one tool at a time. Start with web search, then add email, then add calendar. Too many tools at once makes debugging harder.
- Run it in draft mode for two weeks. Review every output before it goes live.

Freelancing with agents does not replace your expertise. It removes the administrative drag so you can spend more time on the work clients actually pay for.

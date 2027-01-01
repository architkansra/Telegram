# AI agent workflows

# Building AI Agent Workflows That Run Without Babysitting

I stopped treating large language models as chatbots and started treating them as workers on an assembly line. The difference is that a chatbot waits for input, while an agent workflow takes a trigger, makes decisions, calls tools, and ships output without me hovering over every step.

Here is how I build them, what stack I use, and where they still break down.

## What I mean by an agent workflow

An AI agent workflow is a directed graph. It is not a single prompt. It is a sequence of steps where each step can read the output of the previous one, decide whether to continue, call an external tool, or hand off to another agent.

I typically design workflows with four repeating blocks:

1. **Trigger** — a webhook, a cron job, or a new row in a database.
2. **Planner** — an LLM that decides which tool to call next.
3. **Executor** — code that runs the tool and returns structured data.
4. **Router** — logic that sends the result to the next agent or ends the run.

If the graph has cycles, I add a hard step limit. Without one, an agent can loop forever while burning tokens.

## My current stack

I keep the stack boring so I can debug it at midnight.

- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained state machines or role-based agent teams.
- **LLM provider:** OpenAI API with GPT-4o for reasoning and GPT-4o-mini for classification steps.
- **Memory:** Supabase Postgres with pgvector for storing conversation history and extracted entities.
- **Tool execution:** Python functions wrapped as tools, plus n8n for HTTP calls to external APIs.
- **Notifications:** Slack webhooks and Resend for email.

## A concrete workflow: inbound lead qualification

I run a workflow that qualifies new website form submissions. Here is the exact sequence:

1. A form submission hits an n8n webhook.
2. Agent 1 receives the lead's email and company domain. It uses a search tool to pull the company's about page and recent press mentions.
3. Agent 2 scores the lead from 1 to 100 against my ideal customer profile. The criteria are company size, industry, and whether the tech stack matches my integration list.
4. If the score is 70 or above, Agent 3 drafts a personalized outreach email using the research from Agent 1.
5. The draft is written to a Supabase table and flagged for review. I get a Slack notification.
6. If I approve it within four hours, Resend sends the email. If not, the lead goes into a nurture sequence.

Specific numbers from this setup:

- **Timeout per agent step:** 30 seconds.
- **Maximum retries per tool call:** 3.
- **Hard step limit per run:** 12 steps.
- **Average cost per lead:** roughly $0.10 to $0.18 in API tokens.
- **End-to-end latency:** usually 45 to 90 seconds.

I do not let agents send email directly. The human approval step is non-negotiable for outbound communication.

## The honest limitation

Agent workflows are not deterministic. The same input can produce a different tool call or a different summary on two separate runs. I once watched a research agent call the same API five times in a row because it misread its own output and thought the data was missing. That single run cost me about $8 in tokens before the step limit killed it.

The trade-off is autonomy versus predictability. If you need every run to produce byte-for-byte identical output, an agent workflow is the wrong tool. Use a deterministic script instead.

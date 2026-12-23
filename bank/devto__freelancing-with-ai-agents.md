# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Workflow

I started using AI agents for client work after a project that should have taken two weeks dragged into six. The bottleneck wasn’t coding. It was copying data between a CRM, a spreadsheet, and a Slack channel. I built a small agent to handle the handoffs. The client paid a flat fee, I delivered in three days, and the margin changed everything.

## What an agent actually does

An agent is an LLM with access to tools and the ability to chain steps without me clicking every button. It is not a chatbot, and it is not magic. It is a script that decides which tool to use next based on the output of the previous step.

In my work, an agent usually handles three things: gathering information, transforming it, and delivering it somewhere useful. I still write the prompts, choose the tools, and review the results. The agent does the repetitive movement between them.

## The stack I use

I keep the stack boring so I can debug it at 11 p.m. without learning a new framework.

- **Orchestration:** CrewAI for role-based agents, n8n for glue between services
- **Browser automation:** Browserbase for headless scraping when an API is not available
- **LLM provider:** Anthropic or OpenAI API, keys stored in environment variables
- **Client docs and task tracking:** Notion and Linear
- **Payments:** Stripe for invoices and retainers
- **Hosting:** A $5 Linux VPS running Python scripts via cron

I do not use low-code AI builders for client work. If I cannot read the code, I cannot fix it when a website changes its HTML structure.

## A typical project from start to finish

Here is how I handled a recent engagement for a sales consultancy. The client needed monthly lead lists enriched and routed to their sales reps.

**Step

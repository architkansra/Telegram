# Freelancing with AI agents

# How I Freelance Using AI Agents

I charge $175 per hour to build AI agents for small businesses. My first agent was a lead-qualification system that read website form submissions, searched company websites for basic details, scored the lead, and drafted a reply in Gmail. The client paid $2,100 for the build and $300 per month for maintenance. It took me about 14 hours to build and test.

Here is how I structure this work, the stack I use, and where it falls short.

## What I actually build

I do not sell chatbots. I sell agents that take actions across tools. An agent in my workflow reads an input, decides what to do, uses a tool to act, and waits for my approval before anything irreversible happens.

A typical project follows this shape:

1. A form submission arrives on a client’s website.
2. The agent pulls the email and company name.
3. It searches a public business registry for the company size and industry.
4. It scores the lead from 1 to 10 based on rules the client gave me.
5. It drafts an email in Gmail and sends me a Slack message.
6. I review the draft and hit send myself.

The human stays in the loop for sending, billing, and anything involving money or legal commitments.

## My stack

I keep the toolbox small so I do not spend my week learning new platforms.

- **Orchestration:** n8n, self-hosted on a $20-per-month VPS. I use it to connect webhooks, APIs, and logic branches without writing a custom backend for every client.
- **Reasoning:** OpenAI API, GPT-4 class models. I keep temperature low, around 0.2, so the agent follows instructions consistently.
- **Data store:** Google Sheets or Airtable, depending on what the client already uses. I treat a sheet as the agent’s memory for leads, tasks, or contact records.
- **Communication:** Gmail API for drafts, Slack API for alerts, and Twilio for SMS when clients want text notifications.
- **Authentication:** OAuth2 flows handled in n8n so clients connect their own accounts. I never ask for passwords.

Monthly tool costs for me run about $60 to $120, depending on API usage. I bill that separately or bake it into a retainer.

## Pricing model

I use two models depending on the client.

**Project build:** A flat fee based on estimated hours multiplied by my hourly rate. A simple inbound triage agent usually lands between $1,800 and $3,500. Complex multi-tool workflows with custom scrapers can reach $7,000 or more.

**Maintenance retainer:** $250 to $500 per month. This covers API error fixes, prompt tuning, and adding one new tool connection per month. Most clients stay on retainer for at least six months because agents break when third-party APIs change or when the client updates their internal process.

## Steps to get started

If you want to freelance this way, here is the sequence I followed.

**Pick one boring task.** Do not start with “automate my entire sales department.” Start with a single repetitive task that moves data between two apps. Examples: qualifying inbound leads, scheduling social media posts, or summarizing support tickets into a spreadsheet.

**Map it manually first.** Record yourself doing the task three times. Write down every click, every copy-paste, and every decision point. If you cannot explain the logic in five steps, the agent will fail.

**Build in n8n with a webhook trigger.** Connect the input source, add an OpenAI node for the decision step, and connect an output node such as Gmail

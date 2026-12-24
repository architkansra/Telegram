# Freelancing with AI agents

# How I Run a Solo Freelance Practice with AI Agents

I used to spend roughly twelve hours every week on proposals, follow-up emails, and status updates. I closed about two projects a month. The work itself was fine, but the surrounding admin ate the hours that should have gone to billable delivery.

About eighteen months into that pattern, I stopped trying to "use AI" as a chatbot and started treating it as a set of agents: small, scoped automations that could read a trigger, make a decision, and take an action without me in the loop. That shift is what let me go from two projects a month to five or six, without hiring help.

Here is the exact setup I run today, the numbers behind it, and the one trade-off I have not been able to engineer away.

## What I mean by "agent" (and what I do not)

An agent is not a prompt I type into a chat box. In my practice, an agent is a workflow with three parts:

1. A trigger (a new lead form, a paid invoice, a calendar event).
2. A model that interprets the trigger and drafts an action.
3. An integration that executes the action (sends an email, creates a task, updates a record).

If a human still has to copy-paste the output, it is not an agent. It is a template with extra steps.

I run four agents. Each one maps to a stage of the client lifecycle.

## Agent 1: Lead triage and proposal drafting

**Trigger:** A submission on my contact form (Typeform).

**What it does:** An n8n workflow catches the submission, pulls the company domain, and sends a structured prompt to Claude. The model returns a one-paragraph qualification summary, a suggested project tier (small / medium / large), and a draft proposal in my voice. The draft lands in a Notion database with a status of "Needs review."

**Time saved:** I used to spend thirty minutes per proposal. I now spend eight minutes reviewing and editing. At twelve proposals a week, that is roughly four and a half hours back.

**Concrete numbers:** My close rate moved from about one in six to about one in three, mostly because I stopped sending generic proposals. The agent forces me to answer three qualification questions before anything goes out, which filtered out clients who were never going to pay.

## Agent 2: Onboarding and kickoff

**Trigger:** A signed contract and first invoice paid in Stripe.

**What it does:** The workflow creates the client in Airtable, generates a project channel in Slack, schedules a kickoff call through Calendly, and sends a welcome email with a link to a shared Notion workspace. It also creates three default tasks: "send NDA," "collect brand assets," "confirm timeline."

**Time saved:** About forty-five minutes per new client. More importantly, nothing gets forgotten. Before this, I missed sending the asset request on roughly one in four onboardings, which delayed projects by a week.

## Agent 3: Weekly status reports

**Trigger:** Every Friday at 4 PM (scheduled cron in n8n).

**What it does:** The agent reads the Airtable project board, pulls completed tasks from the past seven days, and drafts a status email per active client. It includes what shipped, what is blocked, and what is next. I review each one before it sends.

**Time saved:** An hour and a half per week. The real win is consistency. Clients who receive weekly updates renew at a higher rate; I saw renewals move from roughly sixty percent to roughly eighty percent after I made the reports automatic and reliable.

## Agent 4: Invoice chasing

**Trigger:** An invoice in Stripe that is seven days past due.

**What it does:** Sends a polite, specific reminder that references the project name and the deliverable tied to that invoice. If it is still unpaid at fourteen days, it escalates to a slightly firmer tone and adds a task for me to call.

**Time saved:** I no longer forget to chase. Late payments dropped from about one in five invoices to about one in twelve.

## The stack I actually use

- **n8n** (self-hosted on a $6/month VPS) for orchestration. I chose self-hosted because per-execution pricing on Zapier

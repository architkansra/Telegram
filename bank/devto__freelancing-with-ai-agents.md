# Freelancing with AI agents

# How I Use AI Agents to Handle Freelance Client Work

I used to lose hours every week copying client data between spreadsheets, drafting follow-up emails, and formatting project briefs. That changed when I started building AI agents for my freelance business.

An AI agent, in my setup, is a small autonomous workflow that takes an input, reasons through a set of steps using a language model, and completes actions in other tools without me clicking every button. I do not use agents to replace client relationships. I use them to remove the administrative drag that makes freelancing feel like unpaid labor.

## The stack I run

My current agent stack consists of four pieces:

- **n8n** for workflow orchestration (self-hosted on a small VPS)
- **OpenAI API** (GPT-4o) for reasoning and drafting
- **Google Sheets** and **Airtable** as lightweight databases
- **Slack** for notifications and approvals

I pay roughly $40 per month in API and hosting costs across all active agents. That is cheaper than hiring a virtual assistant for five hours, and the agents do not take sick days.

## Workflow one: client onboarding

Before I had an agent, onboarding a new client took me about ninety minutes. I would read their intake form, summarize their goals, draft a proposal, create a folder structure in Google Drive, and log everything in Airtable.

Now the flow looks like this:

1. The client submits a Tally form.
2. n8n catches the webhook and sends the form answers to GPT-4o with a prompt that extracts budget, timeline, and deliverables.
3. The agent drafts a proposal in Google Docs using my standard template.
4. It creates a row in Airtable with the client name, project value, and start date.
5. It posts a summary to my Slack channel with a link to the draft proposal.

Total hands-on time for me: ten minutes, mostly reviewing the draft before I send it. I have repeated this for over twenty clients without a missed intake detail.

## Workflow two: content repurposing

Several of my clients hire me to turn long-form interviews into blog posts, newsletters, and social updates. I built an agent that ingests a transcript and produces a content package.

Steps:

1. Upload the transcript to a Dropbox folder.
2. n8n watches the folder and sends the text to GPT-4o with separate prompts for each channel: a 1,200-word blog post, a 300-word newsletter draft, and five LinkedIn posts.
3. The agent saves each output as a Google Doc and adds a row to a tracking sheet with due dates.

This saves me roughly four hours per content piece. I still edit everything before it goes live, but the blank-page problem is gone.

## How I price agent-assisted work

I stopped billing hourly for tasks that agents handle. If a project used to take me ten hours and now takes me two because an agent does the first draft, I still charge for the value of the finished work, not for my clock time. I price per project or per deliverable. This means my effective hourly rate goes up as my agents get better.

The trade-off is that agents require maintenance. An API endpoint changes, a prompt starts returning malformed JSON, or a spreadsheet column gets renamed, and the workflow breaks. I spend about two hours a week monitoring and fixing agents. That is time I am not billing directly, but it is cheaper than doing the repetitive work manually every single week.

## How to start without breaking your client work

1. Pick one task you repeat at least three times a month. It should have clear inputs and outputs, such as turning a discovery call into a project brief.
2. Map every manual step in that task on paper.

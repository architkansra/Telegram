# Freelancing with AI agents

# How I Freelance Using AI Agents

I built my first AI agent to handle client intake because I was tired of spending Monday mornings copying form responses into a spreadsheet. That was three years ago, and I have since replaced most of my freelance admin work with a small stack of agents that draft proposals, schedule follow-ups, and generate project briefs. I still do the creative work myself, but the agents handle the repetitive coordination that used to eat half my week.

## What I mean by an AI agent

I do not mean a chatbot that answers questions. I mean a system that receives an input, decides on a sequence of steps, and executes them across different tools without me clicking through each one. For example, when a new client submits a project form, my agent reads the brief, extracts the scope and budget, drafts a proposal based on my templates, creates a folder in Google Drive, adds a row to my tracking sheet, and sends me a Slack message asking for approval before anything goes to the client.

## My current stack

These are the specific tools I use together. The brands may change, but the pattern stays the same.

- **n8n** for workflow automation and connecting apps
- **OpenAI API** for language generation and structured extraction
- **CrewAI** for defining agent roles and task sequences
- **Airtable** as a lightweight client database
- **Stripe** for invoicing and payment links
- **Slack** for internal notifications and approvals

I run the workflow on a small VPS that costs about $20 per month. The API usage adds another $40 to $80 per month depending on volume.

## A typical client onboarding flow

Here is the exact sequence I follow now:

1. A client fills out a Typeform with their project details, timeline, and budget.
2. Typeform sends the submission to n8n via webhook.
3. An agent parses the response and classifies the project type: copywriting, web development, or consulting.
4. Based on the classification, the agent pulls the correct proposal template from Airtable and fills in the client-specific details.
5. The agent generates a Stripe payment link for the deposit amount.
6. Everything lands in a Slack channel where I review the draft proposal and the deposit link.
7. If I approve, the agent sends the proposal email from my address and creates the project folder. If I reject, it flags the submission for manual rewrite.

This process takes me about ten minutes per client, including review time. It used to take me two hours.

## Numbers from my practice

- I manage eight to twelve active clients at a time.
- My project fees range from $1,200 to $4,500 depending on scope.
- Before agents, I spent roughly six hours per week on admin. Now I spend about forty-five minutes.
- My proposal turnaround time dropped from two business days to under four hours.
- The initial setup of the agent workflow took me about forty hours of trial and error.

## One honest limitation

The biggest trade-off is that I never let an agent send client-facing messages without my review. Agents draft quickly, but they can invent deliverables I never agreed to or misquote a client’s budget. I have caught an agent promising a two-week turnaround when my actual capacity was four weeks. Because of that, every email, proposal, and invoice still passes through my inbox before it leaves my system. The agent saves me time, but it does not remove my responsibility for accuracy.

## Why this works for freelancing

Freelancing is a service business, which means reputation and speed matter. Clients do not care whether a human or an agent drafted the initial scope document, as long as the final work is good and the communication is clear. Using agents lets me take on more

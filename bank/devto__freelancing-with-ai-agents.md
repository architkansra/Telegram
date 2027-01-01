# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I hired my first AI agent to handle invoice follow-ups. It reads my inbox, checks which clients have unpaid balances past the due date, drafts a reminder, and waits for my approval before sending. That single task used to take me an hour every Friday. Now it takes five minutes of review.

Here is how I actually use agents in my freelance business, what tools I connect, and where the system breaks down.

## What I mean by an agent

I do not mean a chat window where I paste a prompt and wait for an answer. I mean a system that can chain actions across tools without me clicking every step. It can read a form submission, create a project folder, draft a contract, add a calendar event, and flag missing information—all before I open my laptop in the morning.

The agent is not autonomous in the sense of acting without oversight. I treat it like a junior assistant who works fast but needs a senior editor on every output.

## My stack

I use a Python-based agent framework connected to three services:

- **Email** (via IMAP/SMTP) for reading client messages and sending drafts
- **Notion** for project tracking and client databases
- **Calendar** via API for scheduling and reminders

I run the agent on a small virtual private server. I set a hard monthly limit on API token spending so a runaway loop does not surprise me on the bill. When I started, that limit was $25 per month. I have since raised it to $50 as I added more workflows.

The code is under 400 lines. Most of it is not complex logic; it is glue code that moves data between APIs and formats prompts so the agent knows which fields are required.

## A concrete workflow: client onboarding

Before an agent, onboarding a new client looked like this:

1. Receive intake form
2. Copy details into Notion
3. Draft contract in Google Docs
4. Email contract for signature
5. Create folder in cloud storage
6. Schedule kickoff call
7. Send welcome email with next steps

That took about 45 minutes per client if nothing was missing.

With the agent, the workflow is:

1. Client submits intake form
2. Agent parses the submission and creates a Notion page with the client name, project type, budget, and deadline
3. Agent generates a contract from my template and inserts the client details
4. Agent drafts the welcome email and the kickoff invitation
5. I receive one notification with three items to approve: contract, email, calendar event
6. I click approve on each, and the agent sends them

Total time on my end: about six minutes. The agent handles the rest.

## How this changed my pricing

I still charge per project, not per hour. The agent compresses administrative time, but it does not change the value I deliver to the client. If a website copy project used to take me eight hours including admin, and now it takes two, I do not bill two hours. I bill the project rate.

What changed is capacity. I can take on two additional clients per month without hiring a virtual assistant or working evenings. The agent handles the repetitive parts, and I spend the saved time on actual writing and strategy.

## The honest limitation

Agents are bad at tone and context. My onboarding agent once drafted a contract with the wrong project deadline because it misread a date format in the intake form. It also once sent a follow-up email to a client who had already paid, because the payment webhook had not fired yet.

I cannot fully automate anything that involves money, legal language, or sensitive client data. Every outgoing message still requires my approval. The agent saves me execution time, but it does not

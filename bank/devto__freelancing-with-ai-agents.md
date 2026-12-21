# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I started using AI agents to handle the parts of freelancing I dislike: writing proposals, summarizing client calls, and chasing unpaid invoices. I did not build a custom platform. I connected off-the-shelf tools, wrote explicit rules for when a human must intervene, and kept my direct client relationships intact.

## What I mean by "agent"

In my setup, an agent is an LLM with access to tools and a defined goal. It can read an email, search my project notes, draft a response, and log the output—without me clicking through every step. I still review everything before it reaches a client.

## My stack

- **n8n** for workflow automation and scheduling
- **Make** for connecting form submissions, email, and my calendar
- **Perplexity** for background research on prospective clients
- **Claude** for drafting proposals and call summaries
- **Google Sheets** as a lightweight project database
- **Stripe** for invoicing, triggered by agent-drafted reminders

I run three active agent workflows. Each one handles a specific, repeatable task that used to eat my billable hours.

## Step 1: Lead qualification and first reply

When someone submits my contact form, Make captures the details and sends them to an agent. The agent reads the brief, checks it against my written criteria (minimum budget, realistic timeline, tech stack I actually know), and assigns a fit score from 1 to 10. It then drafts a short reply:

- Score 8–10: Invite to book a discovery call.
- Score 5–7: Ask clarifying questions before scheduling.
- Score below 5: Polite decline with a referral suggestion.

I review the draft and hit send. This cut my intake time from roughly 45 minutes per lead to about five minutes. I still write every final message myself; the agent only prepares the first version.

## Step 2: Proposal drafting

After a discovery call, I paste my rough notes and the client's stated goals into a second agent workflow. The agent:

1. Pulls my standard pricing table from a Google Sheet.
2. Structures a proposal with scope, deliverables, timeline, and payment terms.
3. Flags anything in my notes that contradicts a previous client statement (for example, if they said "two weeks" during the call but "one month" in the email).

I spend 10 to 15 minutes editing the output, then send it as a PDF. Before I used this step, a proposal took me two hours. Now it takes under 20 minutes, and I have sent roughly 40 proposals this way with no client complaints about the format.

## Step 3: Weekly status drafts

For ongoing projects, I maintain a private project board where I log daily progress. Every Friday, an agent reads the week's entries and drafts a status email for the client:

- What was completed
- What is blocked
- What is planned for next week

I read the draft, adjust the tone, and send it. Clients receive consistent updates, and I spend less than five minutes per client per week on status communication.

## Step 4: Invoice reminders

My fourth agent watches my Stripe dashboard and Google Sheet of due dates. When an invoice is three days overdue, the agent drafts a reminder email with the invoice link attached. At seven days overdue, it drafts a firmer note and pauses new work on that project until I confirm payment. I approve each reminder before it goes out. This removed the awkwardness of asking for money and reduced my average payment delay from about 12 days to five.

## One honest limitation

Agents are confident when they should be uncertain. Once, an agent summarized a client

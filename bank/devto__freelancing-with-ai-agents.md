# Freelancing with AI agents

# How I Use AI Agents to Scale My Freelance Work

I used to spend six hours every week manually copying data from client spreadsheets into project briefs, then drafting follow-up emails, then updating my own tracking sheet. It was repetitive, billable, and exhausting. Now I run that same loop with AI agents, and I spend about forty minutes reviewing what they produce.

Here is how I actually do it, what I charge, and where it breaks down.

## What I mean by an agent

I do not mean a chatbot that answers questions. I mean a system that receives a trigger, plans a sequence of steps, uses tools to execute them, and reports back for my approval. The agent can read an email, parse an attachment, write a draft document, push it to a client folder, and log the activity—all without me clicking through each step.

My stack looks like this:

- **Orchestration:** n8n or Make for workflow automation
- **Reasoning:** A large language model accessed via API (I use OpenAI and Anthropic depending on the task)
- **Memory:** Airtable or Supabase to store client context and past deliverables
- **Triggers:** Webhooks from Typeform, Gmail, or Slack
- **Actions:** Gmail API, Google Drive API, and Notion API

I keep the stack boring. The value is not in the tools; it is in defining clear boundaries for what the agent can and cannot do.

## A concrete workflow: client onboarding

When a new client submits my intake form, this happens:

1. The form submission triggers a webhook in n8n.
2. The agent reads the form answers and extracts the project scope, deadline, and budget.
3. It checks my Airtable base to see if I have worked with this client before and pulls relevant style notes.
4. It drafts a project brief in Google Docs using a template I maintain.
5. It creates a folder in Google Drive and moves the brief inside.
6. It drafts an email to the client welcoming them and attaching the brief.
7. It logs the client, project value, and start date in my tracking base.
8. It sends me a Slack message with a link to review the draft email.

I open the draft, change one sentence, and hit send. The entire sequence takes under two minutes of my active time. Previously, this onboarding process took me ninety minutes per client.

## How it changed my pricing

I stopped billing hourly for work that an agent delivers. If I charge $120 per hour and a task used to take three hours, I was capping my earnings at $360 regardless of efficiency. Now I price by outcome. I charge a flat project fee that reflects the value to the client, and I use agents to handle the execution. My effective hourly rate went up because the delivery time dropped, but the client still receives the same quality because I review everything before it reaches them.

I currently run four active agent workflows:

- Client onboarding and brief generation
- Weekly status report compilation from client analytics
- Lead research and personalized outreach drafting
- Invoice reconciliation and payment follow-up reminders

Together they save me roughly twelve hours per week. That time goes into higher-value strategy work or taking on additional clients without increasing my weekly hours.

## The honest limitation

Agents hallucinate. I once had an agent invent a delivery deadline that did not exist in the client’s contract and include it in a draft email. Because I review all outgoing messages, I caught it before sending. But the risk is real. I never let an agent send final deliverables, publish content, or move money without a mandatory human review step. The agent does the draft work; I do the judgment work.

If you are considering this, start with one internal workflow that does not touch clients

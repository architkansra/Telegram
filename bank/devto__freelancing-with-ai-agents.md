# Freelancing with AI agents

# How I Freelance Using AI Agents

I run a freelance business where AI agents handle the repetitive parts of client work while I focus on strategy and final delivery. An agent, in my setup, is an LLM connected to tools and given permission to act across multiple steps without me clicking through every prompt.

Here is the exact system I use.

## The Stack

I use three core tools:

- **n8n** for workflow orchestration
- **Anthropic Claude** for reasoning and writing
- **Supabase** for storing client context and project memory

I connect these to email, Slack, and my CMS through webhooks. The total monthly cost for this stack runs under $100, not including my LLM API usage.

## Step 1: Client Intake Agent

When a potential client fills out my website form, an agent triggers immediately. It reads the submission, compares it against my services list and pricing sheet, and decides one of three things:

1. Send a booking link for a discovery call
2. Send an automated disqualification note if the budget or scope is outside my range
3. Flag the lead for my manual review if it is ambiguous

This agent handles about 70 percent of incoming inquiries. Before I built it, I spent roughly 45 minutes per lead reading forms and typing responses. Now I spend five minutes reviewing the agent’s draft and hitting send.

## Step 2: Project Scoping Agent

Once a client signs, I paste their brief into a second agent. It reads the project goals, target audience, and deliverables, then produces:

- A draft statement of work
- A list of missing requirements I need to ask about
- A proposed timeline with milestones

I review the output, edit where necessary, and send it to the client. Writing a scope document used to take me two hours. With the agent, I finish the review in eight minutes. I have used this process for projects billed between $800 and $2,500.

## Step 3: Delivery Agent

For content and copywriting clients, I use a third agent during production. My workflow looks like this:

1. I record a ten-minute voice memo with my raw notes and interview highlights.
2. The agent transcribes the memo, searches for supporting context using a web search tool, and drafts the first version of the piece.
3. It checks the draft against a brand voice document I uploaded to Supabase.
4. It flags any claims that need citations and suggests headlines.

I then rewrite or approve sections, add my own examples, and publish. The agent does not write the final piece unsupervised, but it cuts my drafting time by roughly half.

## Numbers

I typically manage 12 to 18 active clients per month. Before agents, administrative and drafting work consumed about 20 hours of my week. After implementing this system, that dropped to six hours. My effective hourly rate increased because I bill for project value, not for hours spent copying data between email and a spreadsheet.

## The Honest Limitation

Agents miss nuance. An agent once drafted a client email that sounded professional but misunderstood a technical constraint, which created confusion during the revision round. Because of that, I never let an agent send client-facing messages without my review. The trade-off is clear: I gain speed, but I give up full autopilot. Every output that reaches a client still requires my eyes.

## What I Would Do Next

If I were starting this today, I would build the intake agent first. It has the clearest return on investment because it touches every new client. I would scope the agent narrowly—one task, one tool, one decision—and only connect additional tools after the first workflow runs without errors for a month.

AI agents will not replace freelance judgment, but they can handle the logistics

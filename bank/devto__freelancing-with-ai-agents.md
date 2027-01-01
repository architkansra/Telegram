# Freelancing with AI agents

# How I Freelance by Building AI Agents for Clients

I remember the first client who paid me to build an agent instead of writing custom software by hand. It was a logistics company that needed incoming vendor emails triaged and reply drafts generated. I charged $4,200 for the build and $600 per month for maintenance. The agent still runs without me touching it.

Here is how I run this freelance practice, the stack I use, and the one trade-off I tell every client upfront.

## What I actually sell

I do not sell "AI strategy" or "workshop sessions." I sell agents that do one bounded job well. The services that have paid consistently are:

- Inbox triage and draft replies for operations teams
- Lead research and CRM enrichment from website and LinkedIn inputs
- Invoice parsing and routing to accounting software
- Support ticket categorization and suggested response drafting

The client pays for an outcome, not for a prompt. If the agent does not reduce manual hours, I do not invoice the full amount.

## My stack

I keep the toolset small so I can support it without a dedicated devops person:

- **n8n** for workflow orchestration and tool calling
- **OpenAI Assistants API** or **Anthropic API** for reasoning, depending on which model handles the client's domain better
- **Supabase** for conversation memory and structured state
- **Slack** or email for human-in-the-loop notifications when confidence is low
- **Google Sheets** or **Airtable** as a lightweight database when the client does not have an API-ready system

I avoid building agents that require custom model training. Fine-tuning creates maintenance debt I cannot bill for.

## The project workflow

### Step 1: Record the manual process
Before I write anything, I ask the client to record a Loom video of themselves doing the task manually. I watch for three things: the trigger (an email arrives, a form is submitted), the decision points (is this spam? which department owns this?), and the output (a draft email, a CRM row, a calendar event).

If the process has more than five judgment steps, I scope it down. Agents fail when they are asked to reason about too many edge cases at once.

### Step 2: Define inputs, tools, and outputs
I write a one-page spec:

- **Input:** What starts the agent? (webhook, scheduled poll, email forward)
- **Tools:** What can the agent touch? (Gmail API, HubSpot API, Slack API)
- **Output:** What does it produce, and where does it go? (draft in Gmail, row in Airtable, Slack message)
- **Confidence threshold:** At what probability does a human need to review before anything is sent?

This spec becomes the acceptance criteria for the project.

### Step 3: Build and test against historical data
I build the agent in n8n using the LLM node connected to the chosen API. I then run it against 50 to 100 historical records from the client. I compare the agent's output to what the human did.

If accuracy is below 90 percent on the easy cases, I narrow the scope or add more tool definitions. I do not ship an agent that guesses more than it knows.

### Step 4: Parallel run
For two weeks, the agent runs in shadow mode. It drafts replies or suggests tags, but a human reviews and sends everything. I log every override. The overrides become the next set of instructions.

### Step 5: Handoff and runbook
I deliver a document that covers:

- How to restart the agent if it stops
- What error messages mean
- When to retrain or adjust prompts
- Who to contact if an API key rotates

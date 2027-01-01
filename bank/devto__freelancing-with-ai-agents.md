# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client project I ran through an AI agent was a lead-qualification workflow for a consulting firm. I spent six hours building it, and it handles 40 inbound emails a week without me touching them. The client paid $1,200 for the setup and a $200 monthly retainer for monitoring. That project changed how I price freelance work.

I stopped selling hours. I sell outcomes. An AI agent lets me deliver work that would otherwise take a junior assistant ten hours a week, but I bill for the system, not the time.

Here is the workflow I use, repeated across clients.

## Step 1: Pick a task with clear rules

I only agentify tasks that have unambiguous inputs and outputs. Good candidates:

- Inbound lead triage from a website form
- Weekly competitor price scraping and summary
- Meeting transcript cleanup and action-item extraction
- Drafting social media posts from a blog URL

Bad candidates: anything requiring nuanced judgment, legal sign-off, or emotional context. If I cannot write the decision logic in plain English, I do not build an agent for it.

## Step 2: Map the agent roles

I use CrewAI for most builds because it lets me assign distinct roles to separate agents. For the lead-qualification project, I built three agents:

1. **Researcher** – pulls the sender’s company info from a domain lookup API.
2. **Qualifier** – scores the lead from 1 to 10 based on company size, industry, and budget signals.
3. **Writer** – drafts a rejection or sales outreach email based on the score.

Each agent has a backstory, a goal, and a toolset. The Researcher gets a web search tool. The Qualifier gets no internet access, only the researcher’s output. The Writer gets a Gmail draft tool but no send permission.

## Step 3: Add a human checkpoint

This is non-negotiable. Every agent output lands in a review queue before it reaches a client or a customer. I use a simple Slack webhook: the agent posts the draft, and I click Approve or Edit. Approved items go live; edited items get saved for fine-tuning the prompt later.

The checkpoint catches hallucinations, wrong company names, and tone mismatches. It adds five minutes of my time per batch and prevents embarrassing mistakes.

## Step 4: Connect the pipes

I wire the agents together with n8n for scheduling and API glue. A typical flow looks like this:

- Gmail trigger: new email in `leads@` inbox
- HTTP request: extract sender domain
- Python script: pass data to CrewAI agent crew
- Slack message: post draft for approval
- Gmail action: send approved reply

I host the stack on a $6-per-month VPS running Docker. Total monthly infrastructure cost across three client bots is under $30.

## Step 5: Price for value, not labor

Before agents, I charged $75 an hour for virtual assistant work. After agents, I charge a flat project fee plus a maintenance retainer.

Example pricing structure:

- Discovery and process mapping: $500 flat
- Agent build and testing: $1,000 to $2,500 depending on complexity
- Monthly monitoring and prompt tuning: $150 to $300

Clients pay less than they would for a part-time employee, and I earn more per hour than I ever did billing by time. The risk is that if the agent breaks, I owe the client a fix within the retainer window.

## The honest limitation

Agents drift. A prompt that worked in January can fail in March because the underlying model changed its behavior, or because a third-party API changed

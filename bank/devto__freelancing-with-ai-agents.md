# Freelancing with AI agents

# How I Freelance Using AI Agents

I used to spend Friday afternoons copying project briefs into spreadsheets and chasing clients for missing files. Now an agent handles that while I write code.

AI agents are autonomous workflows that can plan steps, call tools, and complete tasks without me clicking every button. They are not just chatbots that answer questions. An agent can read an email, extract the project scope, research the client's competitors, draft a proposal, and log everything in my CRM—all before I open my laptop.

Here is the system I run, the tools I use, and where it still breaks.

## My agent stack

I built this on a mix of open-source orchestration and no-code glue. The exact brands matter less than the pattern, but these are the tools I actually pay for and debug:

- **CrewAI** or **LangGraph** for multi-agent orchestration
- **OpenAI API** or **Anthropic Claude** for reasoning and writing
- **Perplexity API** for web research with citations
- **n8n** for connecting apps and triggering workflows
- **Google Sheets API** and **Gmail API** as the database and inbox
- **Notion API** as the project archive

## The workflow

I split freelance admin into four agent roles. Each one has a specific job and a hard output.

**1. Intake agent**
When a client submits my contact form, a webhook triggers n8n. The agent reads the brief, pulls out budget, timeline, and deliverables, then scores the lead from 1 to 5. If the score is 4 or 5, it drafts a reply in Gmail and adds a row to my tracking sheet. If it is below 4, it sends a polite referral template.

Time saved: about 45 minutes per new inquiry.

**2. Research agent**
Before a discovery call, I drop the client's website into a research agent. It browses three competitor sites, summarizes pricing models, and writes a one-page brief with citations. I review it for five minutes instead of spending two hours manually clicking through pages.

**3. Proposal agent**
Using the intake notes and research brief, a drafting agent writes the first version of my proposal. It pulls from a library of past proposals I fed it as context. I edit the numbers and tone, then send it. The first draft now takes 20 minutes instead of two hours.

**4. Delivery agent**
After I finish a project, an agent bundles the final files, updates the Notion project page, and sends the invoice link. It also schedules a follow-up email for 30 days later.

## What this changed financially

I charge flat project fees between $1,200 and $3,500. Clients do not pay more or less because I use agents. The difference is entirely on my side: I can take on two extra clients per month without working evenings, because the admin overhead dropped from roughly six hours a week to about ninety minutes.

My effective hourly rate went up because the fixed-fee work stayed fixed while the hidden labor shrank.

## The honest limitation

Agents hallucinate tool calls. An agent might draft an email that promises a deadline I cannot meet, or misread a client's casual comment as a formal approval. I never let an agent send client-facing messages without my review. The system is "set-and-verify," not "set-and-forget." If you are not comfortable editing agent output every time, this will create more work than it saves.

## How to start

1. Pick one repetitive task you do weekly—intake, research summaries, or invoice reminders.
2. Build a single-agent workflow using n8n and an LLM API. Do not start with a five-agent crew.
3.

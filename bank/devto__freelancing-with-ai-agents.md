# Freelancing with AI agents

# I Freelance Using AI Agents—Here Is My Exact Setup

I billed $1,800 last month for a lead-generation project that took me six hours of actual work. The rest was handled by a set of AI agents I configured once and reused across three clients.

I do not call this passive income. It is freelance work with a layer of automation that handles the repetitive parts so I can focus on strategy and client calls. Below is the system I run, the tools I use, and the trade-off I accept every time I deliver work.

## What I mean by an AI agent

To me, an agent is not just a chatbot. It is a small program that takes an input, decides which steps to take, calls tools when needed, and returns a finished output. My agents browse the web, read Google Sheets, draft documents, and send messages through Slack. I set the rules once. The agent repeats them for every new client.

## My stack

I use four main pieces:

- **n8n** for workflow orchestration
- **OpenAI API** for reasoning and writing
- **Google Sheets** as the database and queue
- **Slack** for notifications and approvals

Everything connects through n8n. When a new row appears in my intake sheet, a workflow starts. When an agent finishes a draft, it posts a message to a private Slack channel where I review it before anything goes to a client.

## The workflow I use for every project

### Step 1: Intake
Clients fill out a short form with their target audience, goal, and budget. The form writes directly to a Google Sheet. That sheet is the trigger for the entire agent chain.

### Step 2: Research agent
The first agent takes the client’s industry and target location. It searches for competitor websites, extracts pricing pages, and summarizes the top three value propositions. It writes the results into the same Google Sheet row so I can see them immediately.

### Step 3: Drafting agent
A second agent reads the research summary and the client’s form answers. It writes a project brief or a set of outreach emails. I give it a strict style guide in the prompt: short sentences, no passive voice, one call to action per message.

### Step 4: Review agent
A third agent checks the draft against a checklist I provided. It flags missing details, broken formatting, or tone issues. If it finds a problem, it marks the row as “needs human fix” in the sheet. If it passes, it marks the row as “ready for review.”

### Step 5: Human delivery
I open the sheet, read the flagged drafts, make edits, and send them to the client. I never let an agent send a message directly to a client without my eyes on it first.

## Numbers that matter

- I run this system for **four active clients** at a time.
- Each new client setup takes about **two hours** of agent configuration.
- Once configured, a standard project takes me **30 to 60 minutes** of review time instead of four to six hours of manual work.
- I charge per project, not per hour. My clients pay for the outcome. The agent handles the volume; I handle the quality.

## How I talk to clients about it

I tell clients I use automation tools to speed up research and drafting. I do not say “an AI agent wrote this.” I say “I use a workflow that drafts the first version, and I personally edit everything before delivery.” That sets the right expectation without overselling the technology.

## The honest limitation

Agents are confident even when they are wrong. My research agent once invented a competitor’s pricing tier because it misread a table on a website. I caught it during my review, but if I had skipped that step, the client would

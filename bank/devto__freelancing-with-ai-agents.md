# Freelancing with AI agents

# How I Run My Freelance Writing Business with AI Agents

I used to spend Tuesday mornings staring at a blank Google Doc while a client deadline loomed in my calendar. Now I spend those same mornings reviewing three drafts that my agents already assembled while I was asleep. The difference isn't magic. It is a repeatable pipeline I built once and now run for every paying project.

Here is how I did it, what it costs, and where it still breaks.

## What I mean by an AI agent

An agent is not just a chat window where I type a prompt and wait. It is a small program that can decide which tool to use next, call that tool, read the result, and then decide whether to continue or stop. In my business, agents handle research, drafting, and quality checks. I handle strategy, client relationships, and final sign-off.

## My stack

I built this with tools that have stable APIs and clear pricing, so the setup does not depend on a feature that disappears next month.

- **Orchestration:** CrewAI (Python framework for assigning roles to agents)
- **Language model:** OpenAI API (GPT-4o-mini for drafting, GPT-4 for review)
- **Web search:** Serper API (Google search results returned as JSON)
- **Content storage:** Notion (client briefs, approved drafts, version history)
- **Automation glue:** Make.com (connects Typeform submissions to my agent runner)
- **Payments:** Stripe (invoices sent after delivery)

Total monthly tool cost: about $60, not including API token usage.

## The workflow, step by step

### Step 1: Client intake
A new client fills out a Typeform with their topic, word count, tone, and deadline. Make.com watches that form and pushes the data into a Notion database row. It also triggers a Python script on my laptop that launches the agent crew.

### Step 2: Research agent
I assign one agent the role of Researcher. Its only job is to find three credible sources on the topic and extract key statistics, quotes, and opposing viewpoints.

It uses Serper to run searches, opens the top results, and writes a brief in Notion. A typical run costs me about $0.12 in search and reading tokens and takes roughly three minutes. If I did this manually, it would take me forty-five minutes.

### Step 3: Drafting agent
A second agent, the Writer, receives the brief and produces a first draft. I give it a strict outline: introduction, three body sections, conclusion, and a maximum word count. It outputs Markdown directly into a Notion page.

For an 800-word article, the drafting pass costs about $0.20 in tokens. The first draft is usually 70 percent finished. It reads cleanly but lacks the specific client examples that only the client can provide.

### Step 4: Review agent
A third agent, the Editor, checks the draft against a style guide I uploaded to Notion. It flags passive voice, unsupported claims, and broken links. It does not rewrite; it returns a list of issues with line references.

This step costs roughly $0.08 and catches about half of my embarrassing mistakes before I ever see the text.

### Step 5: My human pass
I open the Notion page, fix the examples, insert the client’s actual product names, and verify every statistic the Researcher found. This takes me twenty to thirty minutes per article.

### Step 6: Delivery and invoicing
I move the Notion page to a “Client Approved” section, export it as a PDF, and email it to the client. Make.com then creates a Stripe invoice for the agreed rate and emails it automatically.

## The numbers

Before agents

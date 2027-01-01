# Agent pipelines

# How I Built an Agent Pipeline for Automated Online Earnings

I used to check my inbox first thing every morning to see if any leads had come in overnight. Now I check a spreadsheet that my agents fill out while I sleep.

An agent pipeline is a chain of autonomous tasks where the output of one agent becomes the input for the next. Instead of one chatbot trying to do everything, I split the work into small, specialized agents that hand off to each other like an assembly line. For online earnings, that means lead capture, research, qualification, outreach, follow-up, and payment logging happen without me touching each step.

Here is the exact setup I run, the tools I use, and the numbers behind it.

## My Stack

I keep the stack boring and replaceable. If one service changes its pricing or shuts down, I can swap it without rebuilding the whole system.

- **n8n**: workflow orchestration and the glue between agents
- **OpenAI API**: reasoning and drafting for each agent
- **Apify**: website scraping and data extraction
- **Google Sheets**: the shared memory where agents read and write
- **Gmail API**: sending outreach and monitoring replies
- **Stripe**: payment processing and commission tracking

Monthly cost runs about $58 across API usage and platform fees, though it scales with volume.

## The Pipeline, Step by Step

I run five agents in sequence. Each one has a single job and writes its result to a row in Google Sheets before the next agent picks it up.

**Agent 1: Intake**
Watches a webhook from my landing page form. When a submission arrives, it parses name, email, website, and budget into structured JSON and appends a row to the intake sheet with status "new."

**Agent 2: Research**
Reads the website column from the intake sheet. It uses Apify to pull the homepage and any pricing page, then asks the model to summarize the business model, likely pain points, and estimated company size in under 100 words. It writes that summary to the research column.

**Agent 3: Qualification**
Takes the research summary and budget field, then scores the lead from 1 to 10 on fit. It looks for three signals: whether the site has a clear contact method, whether the business appears to spend money on software, and whether the submitted budget is above $500. Anything below a 6 gets archived; 6 and above moves to outreach.

**Agent 4: Outreach**
Drafts a personalized email using the lead’s name, the research summary, and a specific observation from their site. It does not send automatically. It creates a draft in Gmail and marks the row as "ready for review." I glance at the draft and hit send. This keeps a human in the loop so nothing weird goes out under my name.

**Agent 5: Follow-up and Finance**
Checks the Gmail thread for replies after four days. If there is no reply, it drafts a short nudge. If the lead replies positively, it creates a Stripe payment link for the service package and logs the expected commission in the finance sheet.

## What the Numbers Look Like

Over the last quarter, this pipeline processed roughly 140 inbound leads. About 34 percent passed qualification. Of those, I sent 47 personalized drafts. Nine became paying clients at an average of $220 each. The pipeline handled the sorting, research, and first drafts; I only wrote the final send and closed the calls.

Time spent maintaining the pipeline: about two hours per week, mostly fixing broken selectors when a target website changes its layout.

## The Honest Limitation

The pipeline is fragile at the edges. Web scraping breaks when a site updates its HTML structure, and language models occasionally misread a pricing page

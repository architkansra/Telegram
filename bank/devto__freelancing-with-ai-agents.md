# Freelancing with AI agents

# Building a Freelance Practice Around AI Agents

I started using AI agents after I realized I was spending more time on project setup than on actual client work. My first attempt was a script that read a client brief, pulled relevant documentation, and wrote a project plan. It saved me about four hours per engagement, and it also made me realize how much of freelancing is repeatable structure.

Here is how I run it, the numbers I track, and where it still falls short.

## What I mean by an agent

To me, an agent is not just a chatbot. It is a small program that receives a goal, breaks that goal into steps, and calls tools—an API, a file system, a search function, or a code interpreter—to finish those steps. I still write the prompts and approve the output, but the agent handles the sequence.

## My stack

I keep the stack boring so it does not break when I am in the middle of a client project:

- Python for orchestration
- OpenAI API for reasoning
- GitHub for version control
- Notion for client and project tracking
- A simple web form for client intake

The total monthly cost for API usage and hosting runs between $40 and $90, depending on how many projects are active.

## The workflow

### Step 1: Client intake
When a new client submits a project through my web form, the data lands in a Notion database. An agent reads the submission and drafts a project brief: scope, deliverables, timeline estimate, and a list of questions I still need answered.

I used to write these briefs manually. It took about 45 minutes per client. The agent produces a first draft in under two minutes. I review it, edit where necessary, and send it to the client for sign-off.

### Step 2: Research
Before I start coding or writing, I need context. I give the agent a list of URLs—documentation, competitor sites, previous work samples—and ask it to extract the relevant constraints.

For example, if a client needs a Shopify integration, the agent pulls the current authentication requirements, webhook limits, and rate limits from the docs, then summarizes them into a one-page reference I keep open while I work.

### Step 3: First draft
This is where the agent does the heaviest lifting. For writing projects, it generates an outline and a rough first draft based on the brief. For development projects, it scaffolds the repository: folder structure, configuration files, and basic API routes.

I do not publish agent output directly to a client. I treat it as a rough draft that cuts my starting time by roughly 60 percent.

### Step 4: Human review
I read every line. I check facts, test code, and rewrite anything that sounds generic. If the agent missed a client requirement, I fix it before the client ever sees it.

### Step 5: Delivery
Once the work is approved, I move the project card to "Done" in Notion and send an invoice. The agent logs the time spent and the tokens used so I can calculate profitability per project.

## The numbers I watch

- **Proposal time:** down from four hours to about 45 minutes per client
- **First-draft speed:** roughly 60 percent faster than starting from a blank page
- **Active projects:** I can comfortably handle three to four concurrent clients without dropping quality, where two used to be my limit
- **Effective rate:** Because I spend less time on setup, my hourly equivalent has gone up even though my project prices have stayed the same

## The honest limitation

Agents are confident about things that are wrong. I have had an agent invent API endpoints, misquote documentation, and write code that looks correct but fails in production. The trade-off is that I spend as much time

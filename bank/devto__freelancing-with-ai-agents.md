# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work

The first time I handed a client a deliverable built by an AI agent, I felt like I was cheating. The client had asked for a weekly competitor briefing. I used to spend Friday afternoons copying prices, summarizing changelogs, and formatting a slide deck. Now an agent does it in about twenty minutes, and I spend the rest of the afternoon on higher-value work.

I freelance as a technical implementer. My clients are mostly small agencies and e-commerce brands that need repetitive knowledge work offloaded. I do not sell "AI strategy." I sell working systems that run without me.

Here is how I structure the work, what I charge, and where it falls short.

## What I mean by an AI agent

An agent is not just a chatbot. It is a large language model connected to tools, given a goal, and allowed to loop until the task is done. In practice, that means an agent can read a Slack message, search a website, write a draft, save it to Notion, and ping me for approval—all without me clicking a button between steps.

I typically build with LangChain or CrewAI for the agent logic, Make.com or Zapier for the glue between apps, and Pinecone or Weaviate when the client needs the agent to reference a private knowledge base. I keep the model choice flexible. The specific provider matters less than the prompt structure and the tool definitions.

## My standard workflow

Every client engagement follows the same five steps. Skipping one usually leads to an agent that looks great in a demo and fails in production.

**Step 1: Map the manual process**
I record myself doing the task once while talking through my decisions. I write down every tool I open, every piece of data I copy, and every judgment call I make. If I cannot explain the process in five bullet points, it is too complex to automate yet.

**Step 2: Choose the trigger**
The agent needs a starting event. Common triggers I use:
- A new row added to a Google Sheet
- A message posted to a specific Slack channel
- A form submission from Typeform or Tally
- An email arriving in a shared inbox

**Step 3: Build the agent crew**
I rarely give one agent the whole job. I split the work into roles:
- Researcher: browses the web or queries the internal database
- Writer: drafts the deliverable based on the research
- Reviewer: checks for hallucinations, missing citations, or brand violations

Each agent gets its own system prompt and a narrow set of tools. The reviewer agent, for example, only has access to a checklist and a reject/approve tool.

**Step 4: Add a human-in-the-loop gate**
The agent drafts. I approve or edit. The approved version goes to the client. This gate is non-negotiable. Clients pay me because the output is reliable, not because it is fully autonomous.

**Step 5: Deploy and document**
I hand the client a short runbook: what triggers the agent, where the outputs live, and how to pause it if something breaks. I also set up a logging channel in Slack so I can see when an agent fails and why.

## Pricing and packaging

I price by outcome, not by hour. A typical engagement looks like this:

- Discovery and process mapping: $500 flat
- Agent build and two weeks of testing: $1,500 to $3,000
- Ongoing maintenance and monitoring: $250 to $500 per month

Most clients break even within two months. If a task used to take a freelancer or employee eight hours a week at $75 per hour, that is $2,400

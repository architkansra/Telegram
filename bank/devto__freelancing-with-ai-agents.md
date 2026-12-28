# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow, Stack, and One Trade-Off

I hire AI agents to handle the repetitive parts of my freelance business. I do not use them to produce final client deliverables without review. Instead, they act as a junior assistant who never sleeps: researching leads, drafting proposals, summarizing intake calls, and writing boilerplate code. I still own the strategy, the client relationships, and the final quality check.

## What I mean by an AI agent

An agent is an LLM wrapped in a loop with access to tools. It can look up information, write to a database, send an email, or run code, then decide what to do next based on the result. I orchestrate mine with CrewAI and LangChain, calling OpenAI models through the API. My agent stack connects to Notion for project tracking, my email for outreach, and Slack for notifications.

Monthly cost: roughly $40 to $90 in API tokens, depending on how many proposals and research tasks I run.

## My weekly workflow

### 1. Lead research and outreach
I give the agent a target industry and a list of domains. It searches for likely decision-makers, pulls public company details, and drafts personalized outreach messages based on what it finds. I review and send them manually.

This saves me about five hours a week compared to manual research and copy-pasting.

### 2. Proposal drafting
After a discovery call, I upload the transcript and my notes. The agent produces a first draft that includes:
- A restated problem statement
- Suggested scope with deliverables
- Three pricing tiers
- A rough timeline

I edit the draft, adjust the numbers, and send it. Proposal time dropped from three hours to about forty minutes.

### 3. Project intake
When a client fills out my intake form, the agent summarizes the responses into a structured task list in Notion. It flags missing information

# Agent pipelines

# Building Agent Pipelines That Earn While You Sleep

I stopped manually checking my inbox for lead notifications. My automated online-earning system now runs on agent pipelines—sequences of independent AI agents, each handling one specific job before passing output to the next.

Here is how I built mine, the tools I use, and where it still falls short.

## What an agent pipeline is

An agent pipeline is not a single chatbot. It is an assembly line. Agent A finds something. Agent B evaluates it. Agent C acts on it. Agent D records the result. Because each agent has one narrow role, I can swap or fix a single step without rebuilding the whole system.

My primary pipeline has four agents:

1. **Lead scout** – searches business directories and contact pages for companies matching my service criteria.
2. **Qualifier** – reads each lead and scores it from 1 to 10 based on budget signals and decision-maker titles.
3. **Outreach writer** – drafts a custom email for every lead scoring 7 or higher.
4. **Sender** – queues the approved email and logs the activity in my CRM.

I set a hard daily cap of 50 leads so the pipeline does not burn through my API budget in a single morning.

## The stack I use

I orchestrate the agents with CrewAI. For search and data gathering I use Serper.dev. The reasoning layer runs on GPT-4. Between agents and my external accounts I use Make.com to move records into Airtable, then out to my email sender via SendGrid.

Each agent gets a system prompt that defines its job, its constraints, and its output format. For example, the qualifier must return only a number and a one-sentence reason. If it returns anything else, the pipeline flags the record for manual review instead of passing it forward.

## A typical run

1. The scout pulls 40 new business contacts from the previous day’s search results.
2. The qualifier scores them. Twelve score 7 or higher.
3. The outreach writer generates twelve custom emails, pulling the company name and a specific detail from their website into the first line.
4. I review the twelve drafts in Airtable. I approve ten, reject two.
5. The sender queues the ten approved emails and marks the rejected leads as “do not contact.”

The whole cycle takes about twenty minutes of my time, mostly spent clicking “approve” on drafts. The rest runs without me.

## Honest limitation

The biggest trade-off is false positives. The qualifier occasionally scores a lead highly because it mentions revenue, even when that revenue belongs to a parent company and the local contact has no buying authority. I lose roughly 15 to 20 percent of my approved outreach to bad qualification, which means I still have to review every draft before it goes out. The pipeline saves time, but it does not remove my judgment from the loop.

## Why this works

Agent pipelines separate thinking from doing. When one agent breaks, the others keep running. When I want to change my offer, I only rewrite the outreach writer’s prompt. When I want to target a new industry, I only adjust the scout’s search terms. That modularity is what keeps the system earning without requiring me to rebuild it every time the market shifts.

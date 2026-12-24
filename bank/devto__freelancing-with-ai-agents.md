# Freelancing with AI agents

# How I Freelance Using AI Agents

I outsourced repetitive freelance work to AI agents after a client project ate forty hours of manual data entry. That project paid $1,200. I rebuilt the same workflow with agents and delivered it in four hours. My effective rate jumped from $30 an hour to $300 an hour.

Here is how I run it, what I charge, and where it breaks down.

## What I mean by an AI agent

I do not mean a chatbot you prompt once and hope for the best. An agent, in my setup, is a multi-step system that receives an input, reasons through a task, uses tools to act on it, and returns a finished output without me clicking every button.

My standard stack looks like this:

- **n8n** for workflow orchestration
- **OpenAI API** for reasoning and generation
- **Pinecone** for storing client context and past work
- **Slack** for agent notifications
- **GitHub** for code delivery when the agent writes software

I keep the stack boring on purpose. The tools change less often than the prompts, and boring tools mean fewer emergency fixes at midnight.

## A real workflow I ship

One of my repeat clients sells B2B software. They needed lead enrichment: take a list of company domains, visit each website, figure out what the company does, and score whether they fit the ideal customer profile.

Manual version: a virtual assistant or junior freelancer spends roughly one minute per domain. For 500 domains, that is eight hours of clicking, copying, and pasting.

Agent version:

1. I upload a CSV of domains to a n8n workflow.
2. The first agent pulls the homepage and meta description using a headless browser step.
3. A second agent reads the text and writes a one-sentence value proposition.
4. A third agent compares that sentence against the client’s ICP criteria and outputs a score from 1 to 10.
5. The results write back to a Google Sheet, and a Slack message pings me when the batch finishes.

The full 500-domain batch runs in about twenty minutes. Token cost is roughly $8. I charge the client a flat $800 per enrichment project.

That is not an anomaly. I have run similar workflows for:

- Content repurposing: one long-form article turned into a LinkedIn post, Twitter thread, and email newsletter
- Code audit: scanning a repository for deprecated dependencies and generating a fix list
- Customer support triage: sorting incoming tickets by urgency and drafting first responses

## How I price agent work

I stopped billing hourly for agent-delivered projects. Hourly billing punishes efficiency, and agents make me efficient.

Instead, I price by outcome:

- **Small workflows** (single task, under 100 records): $300 to $600
- **Medium workflows** (multi-step, CRM or API integration): $1,000 to $2,500
- **Custom agent systems** (memory, multi-agent orchestration, ongoing maintenance): $3,000 and up

I also charge a monthly maintenance retainer for workflows that break when APIs change or when a client’s data format shifts. That retainer usually runs $200 to $500 per month per active agent.

## What I tell clients before we start

I am transparent that I use agents. Most clients do not care how the work gets done as long as it is accurate and on time, but some have confidentiality or security requirements.

Before I build anything, I confirm:

- Whether client data can leave their environment
- Who owns the output and the underlying prompts
- What the error rate tolerance is (agents hallucinate; I build human review steps

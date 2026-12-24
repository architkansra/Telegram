# Freelancing with AI agents

# How I Freelance Using AI Agents

I charge clients for outcomes, not hours. My workflow relies on AI agents that research, draft, and review work before I ever open a document. This is how I structure the business, the tools I use, and where the system breaks down.

## What I mean by an agent

A chatbot answers one question. An agent takes a goal, decides which steps to take, uses external tools, checks its own output, and repeats until the task is done. I treat agents like junior subcontractors: they handle the repetitive legwork, and I handle strategy, client communication, and final quality control.

## My current stack

- **Orchestration:** n8n for workflow automation, with custom code nodes where needed
- **Reasoning models:** OpenAI API and Anthropic Claude, selected by task type
- **Web research:** Serper.dev for search results, Perplexity for sourced answers
- **Multi-agent coordination:** CrewAI, with one agent assigned to research, one to writing, and one to review
- **Version control:** GitHub repositories for prompt templates and workflow JSON exports
- **Delivery:** Notion client portals and Google Docs for final handoffs

Everything runs on APIs I pay for directly. I do not resell subscriptions; I bill for project delivery.

## A typical project walkthrough

A client recently needed 200 qualified SaaS companies showing hiring signals, plus a personalized first-touch email for each.

**Step 1: Define the agent team.** I configured three agents in CrewAI.
- Researcher: identifies companies on job boards and technology directories, verifies they use specific software stacks, and checks for open engineering roles.
- Writer: drafts a 100-word outreach email referencing the company’s tech stack and hiring page.
- Reviewer: flags hallucinated URLs, checks tone against the client’s brand voice, and verifies that each company meets the minimum employee count.

**Step 2: Run the pipeline.** I feed the agents a seed list of domains and a set of exclusion rules. The workflow runs overnight. Total API cost was roughly $12.

**Step 3: Human review.** I open the exported CSV, spot-check 20 rows, and fix formatting issues. This takes about 45 minutes.

**Step 4: Delivery.** I upload the list and email drafts to the client’s Notion workspace. The client imports them into their CRM.

I quoted $1,800 flat for this project. My active involvement was under six hours spread across setup and review. The client received the list in three days instead of the two weeks a manual research assistant would typically need.

## How I price this work

I use flat project fees based on the value to the client, not my time. If an agent reduces a two-week task to three days, the client still pays for the business outcome.

Typical ranges I quote:
- Lead research and outreach list: $1,200 to $3,000 depending on volume and data depth
- Content brief generation with competitor analysis: $800 to $1,500 per brief
- Agent workflow setup and maintenance retainer: $2,000 to $5,000 per month

I include one round of revisions in the base price. Additional agent retraining or prompt engineering is billed separately.

## The honest limitation

Agents fail silently. A research agent can invent a funding round or misread a job board, and the output looks confident. I have sent deliverables with subtle errors because I trusted the reviewer agent too much. Now I always spot-check a sample of rows before delivery, and I build a manual verification step into every workflow. The time saved is real, but it is not zero-touch.

## Getting started

1. Pick

# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Hiring a Team

I used to refer overflow work to other freelancers. Now I build an agent to handle it instead.

An agent, in my practice, is not just a chatbot. It is an LLM connected to tools—email, a spreadsheet, a CRM, a codebase—with a loop that lets it plan, act, and correct itself until a task is done. I use this to take on more client work without hiring subcontractors.

## My stack

I keep the toolbox small so I am not maintaining fragile integrations.

- **Cursor** for writing and refactoring the agent’s code
- **n8n** for orchestrating triggers and connecting apps
- **GitHub** for version control and client handoffs
- **Slack** for agent notifications and approvals
- **Perplexity** for research steps inside agent workflows

I avoid chaining ten different SaaS products. Fewer moving parts means fewer things break at 11 p.m. before a deadline.

## A real project example

A marketing consultant needed a lead intake system. When a prospect filled out a form, she wanted the lead enriched, scored, and routed to the right salesperson, plus a draft reply waiting in her inbox.

I quoted $2,400. In the past, that scope would have taken me about 40 hours of custom coding and manual API wiring. With an agent, I built it in roughly 12 hours. The agent:

1. Watches the form submission via webhook
2. Searches the prospect’s domain and LinkedIn handle
3. Scores the lead based on company size and job title
4. Writes a personalized email draft
5. Posts the draft to a Slack channel for her approval
6. Sends it only after she clicks a confirmation button

She paid the flat project fee. I kept the margin that would have gone to a subcontractor.

## My process for client work

**Step 1: Map the manual process first.**  
I record myself doing the task once while talking through decisions. I write down every if-then branch. If I cannot explain it clearly, the agent will not handle it either.

**Step 2: Decide what stays human.**  
I never let an agent send client-facing work without a human checkpoint. Approvals live in Slack. The agent drafts; I or the client clicks send.

**Step 3: Build the agent in n8n.**  
I create a workflow with a trigger, an LLM node with a system prompt, and tool nodes for the actions. I give the agent read access to the data it needs and write access only to drafts, never to final records.

**Step 4: Test with synthetic data, then live data.**  
I run the agent on 20 fake records first. Then I run it on real data with my own email address as the recipient. I check every output for hallucinations and formatting errors.

**Step 5: Document and hand off.**  
I write a one-page runbook: what the agent does, where it fails, and how to pause it. I commit the n8n export and any Python or JavaScript to a private GitHub repo and invite the client.

## Pricing

I price by outcome, not by hour. If an agent saves a client five hours a week, I charge a project fee based on that value, not on the 12 hours it took me to build. I have found clients pay more readily for “5 hours back every week” than for “AI agent setup.”

## The honest limitation

Agents drift. A prompt that works in January can misfire in March because the underlying model changed or the client’s data format shifted.

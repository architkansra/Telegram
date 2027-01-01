# Freelancing with AI agents

# How I Freelance Using AI Agents

The first time I let an agent handle client intake while I slept, it booked three discovery calls and drafted two proposals before I opened my laptop. I was not using a chatbot to write emails. I was using an autonomous system that read incoming messages, checked my calendar, pulled company details from a website, and wrote personalized replies based on rules I set. That changed how I price and deliver freelance work.

I define an AI agent as software that can plan a sequence of steps, call external tools, and act without me clicking every button. A standard prompt asks a model to write something. An agent decides what to write, where to send it, and whether the task is complete.

Here is how I run my freelance business with agents, the exact stack I use, and where it still falls short.

## My agent stack

I do not build custom infrastructure from scratch. I glue together existing tools so the agents have somewhere to act.

- **Make.com** for orchestration and triggers
- **OpenAI or Anthropic models** for reasoning and drafting
- **Google Sheets** as a lightweight database for leads and client briefs
- **Slack** for approval notifications
- **Gmail** for outgoing communication

A typical automation looks like this:

1. A new email arrives in Gmail with the label "new lead."
2. The agent reads the email and extracts the company name, website, and budget range.
3. It scrapes the company's public services page to understand what they sell.
4. It writes a short, specific proposal draft in a Google Doc.
5. It sends me a Slack message: "New lead from Acme Co. Proposal draft ready. Approve to send?"
6. I click a button in Slack. The agent sends the email from my Gmail account.

Before this setup, I spent about five hours a week on admin and initial outreach. Now it takes me roughly forty-five minutes. That time goes back into billable client work.

## A client project example

One of my recurring clients pays for SEO content packages. I used to do all the research, outlining, and first drafts myself. Each article took me about fourteen hours from brief to finished draft.

I built an agent workflow for that client:

1. I feed the agent a primary keyword and the client's brand voice document.
2. The agent pulls the top ten search results, extracts common headings, and identifies gaps in the existing content.
3. It generates a detailed content brief with target word count, suggested outline, and internal linking opportunities.
4. I review and edit the brief in thirty minutes.
5. The agent writes a first draft based on the approved brief.
6. I rewrite the introduction, add case studies from my own experience, and fact-check every claim.

Delivery time dropped to about six hours per article. The client pays a flat project fee of $1,200 per article. Because I am not selling hours, the efficiency gain increases my effective rate without changing the client's price.

## Pricing when agents do the work

Charging by the hour fights against automation. If an agent cuts a ten-hour task down to two hours, hourly billing punishes me for being efficient.

I switched to project-based and value-based pricing for anything an agent touches.

- Lead generation and outreach: flat fee per qualified meeting booked
- Content production: flat fee per article or per content cluster
- Data cleanup and enrichment: flat fee per thousand records

Example: I charge $3,000 to build a lead-scoring agent that routes inbound inquiries to the right salesperson. A manual virtual assistant doing the same work might cost $8,000 over three months. The client pays for the outcome, not my time.

When I talk to clients, I do not lead with "I use AI agents

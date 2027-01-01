# Freelancing with AI agents

# How I Freelance Using AI Agents

I started using AI agents because I was tired of selling hours. As a freelancer, your income caps when you trade time for money, so I built a workflow where autonomous agents handle the repetitive research and drafting while I handle strategy, quality control, and client management. Here is how it works, what I charge, and where it breaks down.

## What I mean by an agent

A chatbot answers one question. An agent takes a goal, breaks it into steps, uses tools to gather information, and loops until the task is done. I do not sell "AI content." I sell completed work products—prospect lists, SEO briefs, competitor summaries—where an agent did 70 to 80 percent of the labor and I did the final review.

## My stack

I keep the stack boring so it does not break under me.

- **Orchestration:** CrewAI or LangGraph, depending on whether I need sequential tasks or a state machine
- **LLM:** OpenAI API or Anthropic, selected per task based on context window and cost
- **Scraping:** Apify for public web data; Playwright when I need to log into a protected portal
- **Storage:** Supabase for structured outputs; Google Sheets for client handoffs
- **Glue:** n8n to move data between the agent and the client’s CRM
- **Billing:** Stripe, flat project fees only

## A typical project

Last month, a client hired me to build a custom outreach list for 120 B2B SaaS companies. In the past, this would have taken a virtual assistant two weeks. I did it in three days, most of which was prompt tuning and QA.

Here is the exact flow:

1. **Ingestion.** The client uploads a CSV of target domains.
2. **Research.** An agent visits each company’s website, reads the pricing page and blog, identifies the tech stack from public headers, and finds the most likely decision maker by role title.
3. **Drafting.** A second agent writes a personalized first line for cold email based on the research.
4. **Review.** I read every output. I delete hallucinated phone numbers, fix wrong job titles, and rewrite robotic intros.
5. **Delivery.** I push the cleaned data to a shared Google Sheet and invoice a flat fee.

The agent runtime cost me about $35 in API tokens. I billed the client $2,100.

## Pricing and positioning

I stopped charging hourly for agent-delivered work. If I charge $80 per hour and the agent finishes in four hours, I make $320. If I charge $1,800 per project and the agent finishes in four hours, I make $1,800. The client pays for the outcome, not my keystrokes.

My current rate card for agent-built projects:

- Prospect research and enrichment: $1,000 to $3,000 per 100 records
- SEO content brief generation: $600 to $1,200 per brief
- Competitor monitoring setup: $2,500 flat, plus $400 per month for maintenance

I never tell clients the work is fully automated. I say I use "automated research pipelines" and that a human reviews every deliverable. That framing protects me when an agent misses a detail.

## Client management

Clients expect speed when they hear "AI agent." I manage that by setting delivery windows that account for my review time, not just the agent’s runtime. If an agent can research 50 companies in 20 minutes, I still promise delivery in three business days. That buffer lets me fix errors without panic.

I also include a revision round in

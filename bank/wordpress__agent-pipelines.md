# Agent pipelines

# Agent Pipelines for Automated Online Earnings

I run several small automated income sites, and the backbone of each one is an agent pipeline—not one all-knowing bot, but a chain of specialized agents that pass work to each other like an assembly line. I built my first pipeline two years ago because I was tired of manually qualifying leads, writing custom outreach, and chasing replies. Now the pipeline does that work while I focus on offers and traffic.

Here is how I structure it, what tools I use, and where it still needs me.

## What an agent pipeline is

An agent pipeline is a sequence of autonomous steps, each handled by a different agent or prompt, connected by triggers and data stores. Agent A gathers information. Agent B writes a message. Agent C checks quality. Agent D sends it. Agent E follows up if there is no reply. They do not all do the same thing. Each one has one job, one input, and one output.

My typical pipeline has five stages:

1. **Capture** – A visitor submits a form or opts in to an email list.
2. **Research** – An agent looks up public information about the lead.
3. **Drafting** – An agent writes a personalized email or offer message.
4. **Review** – An agent checks the draft for spam triggers, length, and tone.
5. **Delivery and follow-up** – An agent sends the message, logs it, and checks for replies.

## The tools I use

I keep the stack simple so I do not spend more time fixing tools than earning money.

- **Workflow orchestration:** n8n or Make.com. I prefer n8n for self-hosting, but Make works fine if you want a hosted option.
- **Language models:** OpenAI API or Anthropic API, called through LangChain or directly via HTTP requests.
- **Data storage:** Airtable or Google Sheets. Every lead, draft, and outcome gets a row so I can audit what happened.
- **Email sending:** Postmark or SendGrid for transactional email. I do not use my primary domain for cold outreach; I use a secondary domain to protect sender reputation.
- **Payments:** Stripe or PayPal, connected via webhook so the pipeline knows when a lead converts.

## How I build a pipeline step by step

**Step 1: Set the trigger.**  
I connect a form (Typeform, Tally, or a simple HTML form) to a webhook. When someone submits their name, email, and website URL, the webhook fires and creates a new record in Airtable with a status of "New."

**Step 2: Research agent.**  
The pipeline sends the lead's website to a research agent. I give it a strict prompt: find the site's niche, whether it has a contact page, what monetization methods are visible (ads, affiliate links, products), and an estimated traffic tier based on publicly available signals. The agent returns a JSON summary. Cost per lead: roughly $0.01 to $0.02 in API calls.

**Step 3: Drafting agent.**  
A second agent receives the research summary and writes a 120- to 180-word email. My prompt instructs it to reference one specific detail from the research, propose a clear next step, and avoid hype words like "revolutionary" or "guaranteed." It outputs plain text.

**Step 4: Review agent.**  
A third agent reads the draft. If it contains more than one exclamation point, if it is under 100 words, or if it sounds like a template, the agent flags it for rewrite. I set a maximum of two rewrite loops. If it still fails after two tries, the lead goes into a "manual review" folder and I handle it

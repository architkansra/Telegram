# Agent pipelines

# Agent Pipelines: My Setup for Automated Online Earnings

I stopped manually chasing leads and built an agent pipeline instead. It is a chain of autonomous agents where the output of one becomes the input of the next, handling a repeatable business process without me touching it after the initial setup.

Here is exactly how I built mine, what it earns, and where it breaks.

## What an Agent Pipeline Is

An agent pipeline is not a single chatbot. It is a sequence. Each agent has one job, one prompt, and one output format. Agent A qualifies a lead. Agent B researches that lead. Agent C writes the outreach. Agent D sends it. Agent E follows up if there is no reply.

Because each agent is narrow, I can swap one out without rebuilding the whole system. Because they are chained, a web form submission on my site can turn into a paid client while I am asleep.

## My Stack

I run this on a combination of no-code orchestration and lightweight scripting:

- **Trigger:** Typeform or WPForms submission captured by Make.com
- **Agent logic:** Python scripts calling an LLM API (structured JSON output)
- **Research:** Serper.dev or similar search API for company and contact data
- **CRM/airtable:** Airtable base with stages: New, Qualified, Contacted, Replied, Closed
- **Email:** SendGrid API via Make.com
- **Payments:** Stripe payment links generated automatically when a deal reaches the Closed stage

Total monthly tool cost runs roughly $90 to $140 depending on API usage volume.

## The Pipeline Steps

### Step 1: Intake and Qualification
A visitor fills out a form on my site describing their project, budget, and timeline. That data hits Make.com, which sends it to Agent 1.

Agent 1 is a simple LLM prompt:
- Input: form fields
- Task: score the lead from 1 to 10 on fit, estimate project value, and flag missing info
- Output: JSON with `score`, `estimated_value`, `missing_fields`, `reason`

If score is below 6, the lead gets an automated polite decline. If 6 or above, it moves to Agent 2.

### Step 2: Research
Agent 2 takes the lead’s company name and website. It queries a search API, scrapes the homepage and About page, and pulls:
- Industry
- Approximate company size
- Recent blog post or product launch
- Best contact email pattern

It writes a one-paragraph brief and saves it to the Airtable record.

### Step 3: Outreach Drafting
Agent 3 receives the qualified lead plus the research brief. It drafts a short, plain-text email:
- Subject line under 50 characters
- One sentence referencing the research
- One sentence about what I do
- One low-friction call to action (a Calendly link or a reply request)

It saves the draft to Airtable but does not send it yet.

### Step 4: Human Gate and Send
I review the draft once a day. This takes about ten minutes. If it looks right, I flip a checkbox in Airtable. Make.com sees the checkbox, triggers Agent 4, and the email sends via SendGrid.

I keep the human gate because I have had agents hallucinate details or sound too aggressive. The gate costs me ten minutes daily but prevents reputation damage.

### Step 5: Follow-Up
Agent 5 checks Airtable every morning for records in the Contacted stage with no reply after four days. It sends a one-line follow-up referencing the original email. After two follow-ups with no response, the lead moves to a nurture list.

## Numbers I Actually See

- **Agents in chain:** 5
- **Leads processed

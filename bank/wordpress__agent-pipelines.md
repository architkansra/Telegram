# Agent pipelines

# How I Built an Agent Pipeline for Automated Online Earnings

I run three autonomous agents that handle lead qualification, offer generation, and payout tracking without me touching them between deployments. The system accepts an inbound request, runs it through a fixed sequence of language-model agents, and either produces a paid invoice or logs a rejection reason. Everything happens in under two minutes per lead.

Here is how the pipeline is built, what it costs, and where it breaks.

## What an agent pipeline means in practice

An agent pipeline is a directed graph of LLM-powered agents. Each agent receives input, performs a narrow task, and passes structured output to the next agent. Unlike a single chatbot that tries to do everything, a pipeline splits responsibility so errors are easier to isolate and cheaper to fix.

My pipeline has four stages:

1. **Intake agent** — validates the inbound form, checks email format, and scores buyer intent from 1 to 10 based on form answers.
2. **Research agent** — queries public WHOIS and social profile data to verify the business exists and estimates company size.
3. **Offer agent** — combines the intent score and research data to generate a custom service proposal, calculates a price using a fixed rate card, and renders a PDF.
4. **Delivery agent** — sends the proposal via email, creates a Stripe payment link, and writes the record to a database.

If any stage returns an error or a low confidence score, the pipeline halts and flags the record for manual review. No lead gets an offer unless every agent signs off.

## My exact stack and configuration

I orchestrate the pipeline with n8n. The agents themselves run in Python using LangChain, with OpenAI GPT-4o for generation and GPT-3.5-turbo for classification tasks where cheaper inference is sufficient. State is stored in Supabase so a failed run can be resumed without duplicating work. Payments are handled through Stripe, and email goes through SendGrid.

Each agent receives a strict JSON schema. If the model returns malformed JSON, n8n retries the step twice before moving the record to a dead-letter queue. I keep the system prompt for each agent under 400 tokens to reduce latency and cost.

## The step-by-step flow

A lead submits a short form on my WordPress site. The form posts to an n8n webhook.

**Step 1: Intake.** The first agent reads the form fields. It checks whether the email domain is disposable, whether the budget field contains a number, and whether the problem description contains at least twenty characters. It outputs an intent score. Scores below four are rejected automatically.

**Step 2: Research.** For scores of four or higher, the second agent takes the company website from the form, pulls WHOIS registration data, and checks for a LinkedIn company page. It outputs a legitimacy flag and an estimated employee count range.

**Step 3: Offer.** The third agent merges the intent score, legitimacy flag, and employee range into a pricing formula: base rate plus a multiplier for company size. It writes a one-page proposal in Markdown, converts it to PDF, and generates a Stripe checkout link for the calculated amount.

**Step 4: Delivery.** The final agent emails the PDF and checkout link to the lead, logs the transaction in Supabase, and adds a row to an Airtable base I use for bookkeeping.

The entire run takes roughly ninety seconds. API costs average about $0.14 per completed pipeline, mostly from the research and offer agents.

## What the numbers look like

Over a sample of five hundred pipeline runs, roughly sixty percent of leads passed intake. Of those, about seventy percent completed research and received an offer. Four percent of offered leads paid the invoice. That works out to roughly one paid customer for every forty

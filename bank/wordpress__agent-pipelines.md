# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I stopped writing individual follow-up emails and started wiring agents together. An agent pipeline is simply a chain of specialized steps where each agent handles one piece of a job and hands structured data to the next. I use them to move cold traffic from a landing page to a paid offer without touching the lead myself.

Here is the exact pipeline I run, the tools I use, and where it breaks.

## What the pipeline looks like

My pipeline has five agents. The trigger is a webhook from my landing page when someone submits their email. From there, the data moves through:

1. **Intake agent** – Parses the raw webhook, extracts email, intent, and budget range, and outputs clean JSON.
2. **Qualification agent** – Scores the lead from 1 to 10 based on intent keywords and past behavior logged in my spreadsheet. Anything below a 4 gets an automated decline message and exits the chain.
3. **Offer agent** – Matches the lead to one of three offers based on score and tags, then generates a custom affiliate link and short email body.
4. **Delivery agent** – Sends the email through my ESP API, logs the contact to a Google Sheet, and schedules a follow-up for 48 hours later.
5. **Reconciliation agent** – Runs once per day, compares my sheet against Stripe, matches conversions back to the original lead, and flags any mismatches for manual review.

## The stack and the numbers

I orchestrate everything in n8n. The logic inside each agent runs through the OpenAI API using GPT-4o-mini. I store lead history and offer rules in Pinecone so agents can reference past interactions without re-reading the entire sheet. Payments go through Stripe, and email delivery goes through ConvertKit’s API.

Processing one lead through the full chain costs me roughly $0.60 to $1.20 in API and tool fees. I average about 150 leads per month through this pipeline, which puts my monthly agent cost between $90 and $180. The same work done manually would take me several hours each week.

## How I set it up

Step 1: Connect your landing page form to n8n via webhook so every submission creates a new execution.

Step 2: Build the intake agent with a strict JSON schema. Do not let it return free text. Force it to output fields like `email`, `intent_score`, and `budget_tier`.

Step 3: Add the qualification agent. Give it access to your Google Sheet so it can check if the email already exists or if the user previously bought a low-ticket offer.

Step 4: Build the offer agent. Use a simple lookup table: if score is 8–10, offer Product A; if 5–7, offer Product B; if below 5, end the chain.

Step 5: Wire the delivery agent to your email API. Log the result immediately so you have an audit trail if a customer says they never received the link.

Step 6: Add the reconciliation agent as a scheduled trigger, not a webhook. Let it run at the same interval every day and write mismatches to a separate tab in your sheet.

## One honest limitation

Debugging a multi-agent pipeline is harder than debugging a single script. If the intake agent misreads a budget field, the qualification agent scores the lead wrong, the offer agent sends the wrong product, and the reconciliation agent flags a false mismatch. The error compounds silently, and you will not notice it until revenue looks off. I now add a validation step after every agent, but that adds latency and cost.

If you are just starting, build one agent at a time and test it with fake data before chaining it to the next.

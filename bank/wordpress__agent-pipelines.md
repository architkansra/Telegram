# Agent pipelines

# Building Agent Pipelines That Earn While Offline

I run three agent pipelines that handle lead qualification, content distribution, and invoice tracking. The first one cost me $47 to build and now processes about 120 inbound requests per month without me touching it.

An agent pipeline is not a single chatbot. It is a chain of LLM calls connected by tools, where each step passes structured data to the next. Think of it as an assembly line where the worker is a language model and the conveyor belt is your automation software.

## The stack I use

- **n8n** for orchestration. I self-host it on a small VPS for $11 per month.
- **OpenAI API**. I use gpt-4o-mini for classification and extraction, and gpt-4 for drafting and reasoning.
- **Google Sheets** as the lightweight database and audit log.
- **Resend** for transactional email and **Slack** for alerts.

A single pipeline run usually costs between $0.03 and $0.08 in API fees. At my volume, the entire infrastructure runs under $30 per month.

## A concrete pipeline: inbound lead triage

Step 1: A webhook catches a form submission from my website.
Step 2: An LLM extracts name, company, budget, and intent from the raw text.
Step 3: A router splits the flow. If the budget is under $500, the lead goes into a nurture sequence. If it is over $500, I get a Slack alert.
Step 4: Another LLM drafts a personalized reply using the extracted fields.
Step 5: A human approval gate pauses the run. I review the draft in a simple n8n form and click send or reject.
Step 6: The final email is sent, and the result is logged to Google Sheets.

Before this pipeline, I spent roughly 90 minutes every morning triaging inbound messages. Now I review about eight pre-drafted messages instead of 120 raw submissions.

## Where pipelines break

The honest limitation is state management. LLMs are stateless, so if a pipeline step fails halfway through—say, the email send succeeds but the spreadsheet write fails—you can end up with duplicate outreach or missing records. I built a retry queue and a unique run ID for every lead, but debugging a broken loop still costs time and API money. You cannot set it and forget it forever.

If you are starting out, build one pipeline for a repetitive task you already do manually. Map the steps on paper first, then automate only the parts with clear inputs and outputs. The rest should stay human.

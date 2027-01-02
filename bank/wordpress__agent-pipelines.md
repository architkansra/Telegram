# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I run several agent pipelines that handle parts of my online income without me touching them daily. A pipeline is simply a chain of autonomous steps where one agent passes structured output to the next, and the final step produces something monetizable—usually a qualified lead, a published piece of content, or a processed order.

My most stable pipeline has four agents. It begins with a form submission, moves through qualification, content drafting, and delivery, and ends with a payment record. I review the logs once a week. Everything else runs on schedule.

## What Makes a Pipeline Different from a Single Bot

A single agent does one job and stops. A pipeline connects multiple agents so the output of one becomes the input of the next. That separation matters because it lets me replace or fix one step without rebuilding the whole system.

I keep three rules for every pipeline I build:

- Each agent owns exactly one task.
- Agents communicate through structured data, not free-form chat.
- The final agent writes to a system I can monetize directly, such as a CRM, email list, or payment processor.

## The Components I Use

Every pipeline I maintain contains these four layers:

1. **Trigger:** The event that starts the chain. In my setups, this is usually a webhook from a landing page, a new row in a spreadsheet, or a scheduled timer.
2. **Router:** A logic step that decides which path the data takes. For example, if a lead score is below 70, the pipeline sends it to a nurture sequence; if above 70, it goes straight to a sales agent.
3. **Worker agents:** The LLM or script steps that do the actual work. I use one agent to enrich contact data, another to draft outreach copy, and a third to format the final email.
4. **Output connectors:** The destination where value is captured. I write results to Airtable, send them through Gmail, or record them in Stripe.

For tools, I rely on n8n or Make for orchestration, the OpenAI API for language tasks, Google Sheets for temporary storage, and Airtable for the final database. I do not chain more than five agents in a single pipeline; beyond that, debugging becomes slower than the time the automation saves.

## A Concrete Pipeline I Run

Here is the exact flow of one pipeline that supports a low-ticket offer:

**Step 1: Capture.** A visitor submits a form on a landing page. The webhook sends name, email, and answers to two qualification questions to the pipeline.

**Step 2: Qualify.** Agent one checks the answers against a rubric I wrote. It outputs a score from 1 to 10 and a one-sentence reason. I hard-code the rubric so the agent does not drift over time.

**Step 3: Draft.** Agent two writes a personalized follow-up email using the score and reason. It pulls from a template library I maintain in a Google Sheet. The draft is capped at 120 words.

**Step 4: Deliver.** The pipeline sends the email through Gmail, logs the contact in Airtable, and tags the record as "contacted."

I budget $0.50 per full pipeline run for API costs. If a step fails, the system retries twice before pausing and sending me an alert. I do not let agents send emails without a human-readable draft first, which means I spot-check the first twenty runs of any new pipeline.

## How I Build One

1. **Map the outcome.** I write down exactly what the finished pipeline must produce—a paid invoice, a booked call, or an uploaded article—and I name the tool that receives it.
2. **Pick the trigger.** I choose the event that starts the chain and test that the data arrives complete.
3.

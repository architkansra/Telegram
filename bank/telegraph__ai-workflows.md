# AI workflows

# My AI Workflow for Client Intake and Drafting

I used to spend Tuesday mornings copying form entries into a spreadsheet, then drafting the same three emails by hand. It was repeatable, boring, and easy to mess up when I was tired. I built an AI workflow to take over the mechanical parts, and I still use the same setup whenever a new project comes in.

Here is how it works, step by step.

## Step 1: Capture the intake

Clients fill out a short form with seven fields: name, company, project type, budget range, deadline, goals, and any reference materials. When the form is submitted, it triggers an automation scenario in Make.com. I pay about $10 a month for the plan that handles this volume.

## Step 2: Log and enrich

The automation creates a new record in Airtable. All seven fields land in their own columns. I added a formula field that flags any submission missing a required answer, so incomplete briefs never reach the AI.

## Step 3: Draft with an LLM

The automation sends the brief to an LLM API—I use OpenAI’s—through a custom prompt I wrote once and have not changed in months. The prompt asks the model to:

- Summarize the client’s goal in two sentences.
- List three recommended deliverables.
- Draft a project overview email in my voice.

The model returns the text in under ten seconds. I set a hard monthly cap of $50 on API spending so a runaway loop cannot surprise me.

## Step 4: Review and send

The draft lands in a Google Doc inside a client-specific folder. The automation also posts a Slack message to my workspace with a link to the doc. I open it, read the model’s output, and make three kinds of edits:

1. Fix any invented details (the model sometimes adds constraints that were not in the brief).
2. Adjust the tone if the client sounds more formal or casual than the template assumes.
3. Paste the final email into Gmail and send it manually.

I never let the automation send email on its own.

## Step 5: Archive

Once I mark the Airtable record as “Contacted,” the automation moves the row to a separate base for closed intake. That base is my searchable history if a client comes back six months later.

## The trade-off

The workflow saves me roughly 40 minutes per client, but it is not hands-off. I still review every draft because the model can sound plausible while getting a detail wrong. If you are not willing to read the output before it reaches a client, this setup will create more work than it removes.

## What you need to replicate it

- A form tool (Typeform, Tally, or Google Forms)
- An automation platform (Make.com, Zapier, or n8n)
- A database (Airtable or Google Sheets)
- An LLM API account with a spending limit
- A document tool (Google Docs or Notion)
- A chat tool for notifications (Slack or Discord)

Start with one repeatable task. Build the workflow for that task only. Add the next piece once the first one runs without errors for a month.

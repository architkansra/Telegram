# AI workflows

# My AI Workflow for Client Onboarding and Invoicing

I used to copy client call notes from a Google Doc into an invoice template, then draft a follow-up email by hand. I did this for every new project, and it ate up a full afternoon each week. I built an automated workflow to handle the repeatable parts so I only review and approve instead of typing from scratch.

Here is the setup I run, the exact steps, and where it still needs me.

## The tools I use

- **Airtable:** one base with a `Clients` table and a `Projects` table. When I paste raw call notes into a `Notes` field, that row becomes the trigger.
- **Make.com:** the automation platform that watches Airtable and moves data between apps. It costs roughly $10 per month for the operations volume I use.
- **OpenAI API:** I send the call notes to a language model with a system prompt that tells it to extract project scope, deliverables, timeline, and budget. API usage runs about $15 to $20 per month at my volume.
- **Gmail:** Make creates a draft email, not a sent email. I review it before it goes out.
- **QuickBooks Online:** Make pushes the finalized line items into an invoice draft.

Total monthly software and API cost: around $45.

## The workflow, step by step

1. **Trigger:** I paste client call notes into the `Notes` field in Airtable and change a status dropdown to `Ready to process`.
2. **Extraction:** Make sends the notes to the OpenAI API with this instruction: *Extract the client name, project name, deliverables, due date, and budget. Return JSON only.* The model returns structured data in about three seconds.
3. **Drafting:** Make takes that JSON and asks the model to write a short onboarding email and three invoice line items with descriptions and amounts.
4. **Population:** Make writes the extracted data back into the Airtable `Projects` table and creates a draft in Gmail addressed to the client. It also creates a draft invoice in QuickBooks with the line items.
5. **Notification:** Make sends me a Slack message: `Project draft ready for review.` The message includes links to the Airtable record, the Gmail draft, and the QuickBooks draft.

From trigger to finished drafts takes under two minutes. I process roughly ten to fifteen projects per month this way.

## What I actually do

I open the Slack notification, check the Airtable record against my original notes, glance at the Gmail draft to make sure the tone matches the client, and verify the invoice totals. If everything looks right, I send the email and approve the invoice. If something is wrong, I edit the Airtable record and rerun the scenario.

I save about five hours per week on administrative writing. The workflow does not replace my judgment; it removes the copying, formatting, and first-draft typing.

## The honest limitation

The model sometimes misreads a spoken number and puts an extra zero on an invoice line item, or it softens a direct client instruction into vague language. Because money and client trust are involved, I never let the workflow send anything automatically. The trade-off is speed versus full autonomy: I get the drafts instantly, but I still have to review every output before it leaves my inbox.

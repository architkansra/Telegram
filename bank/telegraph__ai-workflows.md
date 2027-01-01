# AI workflows

# How I Built an AI Workflow That Runs While I Sleep

I used to spend my mornings copying lead details from a web form into a spreadsheet, then drafting individual follow-up emails by hand. It took about 15 minutes per lead, and I was capping out at ten leads a day before the administrative work swallowed my actual productive time.

I replaced that manual loop with a three-step AI workflow built on tools I pay for out of pocket. Here is how it is put together, what it costs, and where it still needs me.

## Step 1: Capture the trigger

When someone submits a form on my site, the submission hits an automation platform (I use Make.com; Zapier works the same way). The platform watches for new entries and passes four fields—name, email, project type, and budget—into the next step. No code is required here, just a webhook connection and a mapping of fields.

## Step 2: Let the model draft the response

The automation sends those four fields to a large-language-model API with a prompt I wrote once and saved as a template. The prompt asks the model to:

- Categorize the lead as low, medium, or high priority based on budget and project type.
- Draft a short reply under 120 words that acknowledges the specific project type.
- Flag any submission missing an email address for manual review.

The model returns the draft and the category. I set the temperature low so the output stays consistent and does not wander into creative tangents.

## Step 3: Route the output

The automation drops the draft into a Google Sheet row next to the original submission. High-priority leads also trigger an email to me with the draft attached so I can approve and send it. Medium and low-priority leads stay in the sheet for a weekly batch review. I do not let the model send email directly without a human looking at it first.

## The numbers

I process roughly 40 submissions per week. Each one used to take 12 to 15 minutes of manual handling. Now I spend about two minutes reviewing the draft and hitting send. The stack costs roughly $18 per month in API credits plus $9 per month for the automation platform. That is less than one hour of my time at my usual billing rate, so the workflow pays for itself in the first week.

## The trade-off

The workflow is not fully autonomous. If a form field changes its name or the API prompt drifts, the automation can break or misclassify a lead. I still check the sheet once a day to catch errors, which means I save time but do not eliminate oversight entirely.

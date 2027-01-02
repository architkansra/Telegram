# AI workflows

# Building AI Workflows That Actually Make Money

I started selling AI workflow setups after I realized most people buy prompts but never fix the process around them. A prompt alone does not collect payment, update a spreadsheet, or follow up with a client. A workflow does. I now spend most of my week connecting tools through APIs and charging flat fees for the automation, not the content.

Here is how I build them, what I charge, and where the system breaks down.

## The workflow I use for client onboarding

When a new client fills out a Typeform, the following sequence runs without me touching it:

1. Typeform submission creates a row in Airtable.
2. Make.com watches that Airtable base for new records.
3. The scenario pulls the client’s website URL and sends it to Perplexity for a quick summary.
4. That summary plus the form answers go into an OpenAI assistant with a custom instruction set.
5. The assistant drafts a project brief and a pricing estimate in Google Docs.
6. Make sends me a Slack message with a link to the doc and two buttons: approve or request changes.
7. If I approve, Make creates a Stripe invoice and sends the client a welcome email through Gmail.

The whole chain takes about ninety seconds. Before I built it, I spent forty-five minutes on research and drafting per client. Now I spend two minutes reviewing and clicking approve.

## Tools I actually use

I do not use every AI tool on the market. I use a small stack because more tools mean more break points.

- **Make.com** for the automation logic. It handles conditional branching better than Zapier for multi-step client work.
- **OpenAI API** via Assistant API for drafting and summarizing. I use the gpt-4o-mini model for simple classification and gpt-4o for client-facing writing.
- **Airtable** as the lightweight database. It holds client info, project status, and invoice numbers in one place.
- **Google Docs** for drafts that need human editing before delivery.
- **Stripe** for invoicing. The workflow generates the invoice; I do not type amounts by hand.
- **Slack** for my review gate. I never let an AI send a client email without my click.

## Pricing model that works

I charge three ways for this work:

- **Setup fee:** $500 to $1,500 per workflow, depending on how many apps are involved and how much prompt engineering is needed.
- **Maintenance:** $100 to $250 per month. APIs change, connections break, and clients add new steps.
- **Revenue share:** Occasionally I take 10 percent of earnings from a workflow I built for a content site, but only when the client insists and the math is clear.

One workflow for a freelance copywriter now saves her roughly six hours per week. She pays me $200 a month to keep it running, which is cheaper than hiring a virtual assistant for the same time block.

## Step-by-step: how I build a new workflow

1. **Record the manual process.** I do the task myself three times and write down every click, copy-paste, and decision point.
2. **Identify the trigger.** It is usually a form submission, an email with a specific label, or a new row in a spreadsheet.
3. **Map the data.** I list exactly what information moves from step to step. If a field is missing, the workflow stops and alerts me.
4. **Write the prompt.** I keep it under 500 words and give the AI one job: summarize, classify, or draft. I never ask it to do three things at once.
5. **Build in Make.** I connect the trigger, add the AI module, then add the action module (email, invoice

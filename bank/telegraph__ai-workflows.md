# AI workflows

# How I Built an AI Workflow That Runs While I Sleep

I used to spend Thursday mornings copying figures from PDF invoices into a spreadsheet. It was a four-hour job. I built a workflow that now handles the same volume in under half an hour, mostly without me touching it.

## The intake

I set up a dedicated email address. When a supplier sends an invoice, it lands there. An automation platform watches that inbox, grabs the attachment, and passes it forward the moment it arrives. I no longer download files manually.

## The extraction

The attachment goes to a large-language-model API with a strict prompt: return vendor name, invoice number, total amount, tax, and due date as clean JSON. I parse that JSON into fields and push them into a database. The prompt is short—under 100 words—and I keep it in a text file so I can swap models without rebuilding anything.

## The routing

From the database, the workflow branches. If the confidence score is above 95 percent, the record is marked ready for payment. If it falls below that threshold, it drops into a review queue. I check that queue once a day. It usually contains five or six items out of 120.

## The numbers

Before automation, I processed roughly 120 invoices a month in about four hours. Now the same batch takes me 25 minutes of review time. My error rate dropped from around eight percent to roughly one percent, mostly because the model does not transpose digits when it reads a table.

## The honest limitation

The system breaks when a vendor changes its invoice layout. A new logo, a shifted column, or a handwritten note can trip the extraction step, and I still need a human to handle those edge cases. It is not fully hands-off; it is hands-light.

If you are building something similar, start with one repeatable document type, write a prompt that demands structured output, and never let the automation write to your final system of record without a review step for low-confidence results.

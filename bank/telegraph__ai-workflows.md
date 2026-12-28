# AI workflows

# How I Automated Invoice Processing With an AI Workflow

I used to spend two hours every Monday morning copying invoice details from emails into a spreadsheet. It was repetitive, and I kept missing due dates. I built a workflow that now handles most of it without me touching the inbox.

Here is the setup I use.

## The tools

- Gmail for incoming mail
- Make as the automation platform
- OpenAI's API for reading and extracting data
- Notion for storing the records
- Slack for alerts

## The workflow, step by step

1. **Capture.** Gmail watches for any new message labeled "Invoices." When one arrives, Make triggers immediately.
2. **Extract.** Make sends the email body and attachments to OpenAI with a prompt that asks for four fields: vendor name, invoice number, amount due, and payment date. I ask the model to return plain JSON so the next step can parse it reliably.
3. **Validate.** I set a confidence threshold. If the model is confident enough, the data moves forward. If not, Make applies a "Needs Review" label in Gmail and stops.
4. **Record.** When extraction passes, Make creates a row in a Notion database with the vendor, amount, and due date.
5. **Notify.** Make sends a Slack message to a channel I check daily, listing the new invoice and linking to the Notion row.

## What it actually does

This workflow processes about forty invoices a month for me. Roughly nine out of ten are extracted and logged without any manual input. The remaining ten percent land in the review label because the email was formatted oddly or the PDF was a scanned image. I spend about fifteen minutes clearing those, which saves me roughly five hours a month compared to manual entry.

## The honest trade-off

The system breaks when a vendor changes their invoice layout. A new logo placement or a shifted table can confuse the extraction step, so I have to update the prompt occasionally. I accepted that maintenance cost because the time saved on routine invoices is worth more than the occasional tweak.

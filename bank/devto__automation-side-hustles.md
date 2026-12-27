# Automation side hustles

# Automation Side Hustles

I run a small side hustle that creates custom PDF invoices for freelancers and small businesses. The workflow is built entirely with no‑code tools, and it generates a steady stream of income without requiring me to be online at any particular hour.

## The Setup

1. **Google Sheet** – I keep a master sheet with columns for client name, email address, invoice number, amount, due date, and status. Each new client row is added manually when a contract is signed.

2. **Make (formerly Integromat)** – I use Make to watch the sheet for new rows. The scenario is triggered when a row is added, then it performs three actions:
   - Calls the PDFMonkey API to render a PDF invoice using a pre‑designed template. The template includes placeholders that are replaced with the row values.
   - Sends the generated PDF to the client’s email via Gmail. I use the “Send Email” module, attaching the PDF and adding a brief message.
   - Updates the “status” column to “Sent” so I can track which invoices have been delivered.

3. **Python Script (optional)** – For clients who request a summary report, I have a lightweight Python script hosted on Google Cloud Functions. The script pulls the sheet data via the Google Sheets API, aggregates the totals for the past 30 days, and emails a CSV file to the client. The script runs on a schedule that I set once, then it processes data automatically.

## Concrete Numbers

- The Google Sheet contains roughly 150 active rows at any given time.
- Each Make scenario processes about 12 rows per hour, which translates to roughly 288 invoices per day when the workflow runs continuously.
- The PDF generation step takes an average of 0.8 seconds per invoice, so the bottleneck is the email sending, which averages 2.5 seconds per message.
- I charge $30 per invoice, which results in about $9,000 of monthly revenue when the system is operating at full capacity.

## The Honest Limitation

The biggest trade‑off is the initial learning curve. Setting up the Make scenario required me to spend several evenings debugging API authentication and mapping fields correctly. While the ongoing operation is hands‑free, the first two weeks demanded a time investment that could have been spent on other income‑generating activities. Once the workflow is stable, the maintenance effort drops to less than an hour per month for monitoring logs and handling occasional API updates.

## Why It Works

- **Scalability** – Adding a new client only requires a single row in the sheet; the automation scales linearly without extra manual work.
- **Low Overhead** – All tools have free tiers that cover the volume I generate, keeping monthly costs under $20.
- **Reliability** – The system logs each step in Make, so I can quickly see if a failure occurs and re‑trigger the scenario manually.

If you have a repetitive task that can be represented in a spreadsheet or a simple API call, building an automation side hustle can turn that routine into a revenue stream with minimal ongoing effort. The key is to choose tools that integrate cleanly and to invest the upfront time needed to iron out the details.

# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I used to pay $29 a month for a workflow tool that did one thing: it watched a Gmail label, parsed PDF attachments, and appended rows to a Google Sheet. After six months, I realized I was paying for infrastructure I already owned. I rebuilt the same pipeline for zero dollars using self-hosted software, free tiers, and a laptop that was already sitting on my desk. I have been running it that way for over two years.

Zero-cost automation means replacing subscription services with open-source tools, generous free tiers, and hardware you already control. It does not mean using "free trials" that expire. It means designing systems where the marginal cost of running another workflow is zero.

## The stack I actually use

I run four layers. None of them require a credit card.

**Orchestration:** n8n, self-hosted via Docker. I run it on an old Intel NUC that also acts as a home media server. The community edition is source-available and free to self-host. It handles visual workflow building, HTTP requests, and branching logic without the per-task pricing of cloud automation platforms.

**Scheduling and lightweight compute:** GitHub Actions. Private repositories include 2,000 free minutes per month. I use about 45 minutes a month for nightly checks and data syncs. For anything that needs to run more frequently than once a day, I fall back to cron on the NUC.

**Glue logic:** Google Apps Script. It is free, triggers on time intervals or Gmail events, and reads/writes Google Sheets natively. I use it as the bridge between Gmail and my self-hosted n8n instance.

**Storage:** SQLite. A single file on the NUC’s SSD. No managed database, no connection limits, no monthly bill.

## A concrete workflow: invoice intake

Here is the exact pipeline I run for processing vendor invoices.

1. **Capture:** Gmail applies the label `invoices` to any message with a PDF attachment from a known vendor domain.
2. **Trigger:** A Google Apps Script bound to that Gmail account runs every five minutes. It searches for threads with the `invoices` label, downloads the PDF attachments to Google Drive, and sends an HTTP POST to my n8n webhook with the file URL, sender address, and timestamp.
3. **Parse:** n8n receives the webhook, downloads the PDF, and runs it through a local OCR node (Tesseract, wrapped in a Python script executed via n8n’s Execute Command node). It extracts the invoice number, total amount, and due date.
4. **Validate:** A code node checks that the total is greater than zero and that the invoice number does not already exist in the SQLite database. If it is a duplicate, n8n stops and logs the event.
5. **Store:** n8n inserts the row into SQLite and appends a copy to a Google Sheet for my accountant.
6. **Notify:** n8n sends a Slack message via an incoming webhook to a private channel. The message includes the amount and a link to the source PDF in Drive.

I process roughly 40 invoices a month this way. The total compute time is under ten minutes. The cost is $0. The previous SaaS version cost $348 per year.

## A second workflow: automated backups

Every night at 02:00, a GitHub Actions workflow runs on a schedule. It connects via SSH to the NUC, tars the n8n data folder and the SQLite database, encrypts the archive with age, and pushes it to a private GitHub repository using Git LFS. The repository retains 90 days of history. Restoration takes one command

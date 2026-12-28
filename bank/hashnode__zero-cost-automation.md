# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without Paying for SaaS

I built my first automation on a repurposed laptop and a free GitHub account. It has been moving data between spreadsheets and email for years without charging me a cent. Zero-cost automation does not mean signing up for a "free trial" that converts to a paid plan after fourteen days. It means choosing tools with no mandatory subscription and hosting them on hardware you already own or on platforms that offer permanent free tiers.

Here is the stack I actually use, the exact workflow I run, and the one trade-off you should accept before you start.

## The stack

I self-host everything on a single machine running Ubuntu Server with 4 GB of RAM. The machine sits on my home network and draws about 15 watts at idle. If you do not have spare hardware, a Raspberry Pi works just as well.

- **n8n** (self-hosted via Docker) for workflow orchestration. I allocate 512 MB of RAM to the container.
- **Python 3.11** for custom logic where n8n nodes fall short.
- **SQLite** for local state. No managed database fees.
- **GitHub Actions** for scheduled triggers that do not require a server to stay awake 24/7.
- **SMTP** through a free email account for outbound notifications. Most providers cap this at around 500 messages per day.

To start n8n, I run:

```bash
docker run -it --rm \
  -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  n8nio/n8n
```

The data volume persists workflows and credentials across container restarts.

## A concrete workflow: invoice ingestion

This is the automation I run weekly. It processes PDF invoices dropped into a watched folder and logs them to a spreadsheet.

**Step 1: Watch the folder.**  
A Python script polls `/home/user/invoices/incoming` every 30 seconds using `watchdog`. When a new `.pdf` appears, it passes the filename to n8n via a webhook.

**Step 2: Extract text.**  
The Python script calls `pdftotext` (from `poppler-utils`) to convert the PDF to plain text. I process files in batches of 100 rows to avoid memory spikes on the low-RAM host.

**Step 3: Parse line items.**  
An n8n workflow receives the text and runs a Function node with regex patterns for invoice numbers, dates, and totals. If a pattern fails to match, the workflow routes the item to a "review" queue instead of crashing.

**Step 4: Write to a spreadsheet.**  
n8n appends the parsed row to a Google Sheet using the Google Sheets API. A free Google account is sufficient; I stay under the daily quota by limiting runs to once per day.

**Step 5: Notify and archive.**  
The workflow sends an email through SMTP confirming the import, then moves the PDF to `/home/user/invoices/processed`. The entire chain takes about 45 seconds per file.

## Scheduling without a paid cron service

I use GitHub Actions for triggers that must fire on a calendar schedule, such as a nightly data sync. The workflow file looks like this:

```yaml
name: Nightly Sync
on:
  schedule:
    - cron: '0 2 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Trigger n8n webhook
        run: curl -X POST https://your-domain/webhook/nightly-sync
```

This costs nothing and runs on GitHub's infrastructure. The only requirement is that your

# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without Paying for Middleware

I stopped paying for automation tools after my monthly bill crossed $40 for moving data between three apps. The workflows were simple: watch a folder, parse a file, send a message. I rebuilt the same system using only free tiers, open-source software, and hardware I already owned. It has run for over a year without a single subscription charge.

## The stack I actually use

I run everything on a single Raspberry Pi 4 with 4 GB of RAM, though an old laptop or a free cloud tier works too. The core pieces are:

- **n8n** (self-hosted via Docker): visual workflow builder, no per-execution fees.
- **GitHub Actions**: scheduled triggers and lightweight script execution. Free accounts get 2,000 minutes per month on private repositories.
- **Google Apps Script**: serverless JavaScript that runs on Google’s infrastructure at no cost for personal use.
- **Telegram Bot API**: free notifications and alerts.
- **Cron**: built into Linux for recurring shell scripts.

Total monthly cost: $0.

## Step 1: Host n8n for free

I install n8n using Docker Compose so I own the data and the execution engine. A basic `docker-compose.yml` looks like this:

```yaml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n
    restart: always
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=localhost
      - N8N_PORT=5678
      - N8N_PROTOCOL=http
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=change_this
    volumes:
      - ./n8n-data:/home/node/.n8n
```

Running `docker compose up -d` gives me a workflow editor at `http://localhost:5678`. Because it is self-hosted, there are no limits on how many workflows I build or how often they run, other than my hardware’s RAM and CPU.

## Step 2: Trigger automations without a paid scheduler

I use three different triggers depending on the job:

1. **Webhook**: n8n exposes a URL. When my website contact form submits, it POSTs to that URL and starts the workflow instantly.
2. **Cron node**: Built into n8n. I set one workflow to run every Monday at 09:00 to pull spreadsheet data and send a summary.
3. **GitHub Actions**: For tasks that need to run even when my Pi is offline, I push a Python script to a private repo and schedule it with a GitHub Actions workflow file:

```yaml
name: Weekly Backup
on:
  schedule:
    - cron: '0 2 * * 0'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: python backup.py
    env:
      TELEGRAM_TOKEN: ${{ secrets.TELEGRAM_TOKEN }}
      CHAT_ID: ${{ secrets.CHAT_ID }}
```

This gives me a redundant scheduler at zero cost.

## Step 3: Move data between free services

A typical workflow in my setup does the following:

1. Trigger: New row added to a Google Sheet via Apps Script webhook.
2. Transform: Extract the email and amount fields.
3. Action: Send a Telegram message to me with the details.
4. Action: Log the event to a local CSV file on the Pi.

n8n handles the mapping visually. I do not pay for Zapier tasks or Make operations because the data never leaves infrastructure I control

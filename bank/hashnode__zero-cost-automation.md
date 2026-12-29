# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying a Monthly Fee

I stopped paying for automation when my monthly bill reached $29 for a workflow that took five seconds to run. The task was simple: take a form submission, add a row to a spreadsheet, and send me a message. I rebuilt the same pipeline for zero dollars using tools I already had access to, and it has run unattended for months.

Here is the exact stack I use, the steps I followed, and the one trade-off I accept.

## The tools I actually use

I do not rely on a single paid SaaS platform. Instead, I combine free-tier services and self-hosted software so no single vendor can charge me later.

- **n8n** (self-hosted): A visual workflow engine. I run it on an old laptop at home using Docker. No subscription, no task limits, no credit card required.
- **Google Apps Script**: Free with any Google account. I use it for lightweight triggers inside Google Sheets and Gmail.
- **GitHub Actions**: Free for public repositories, and included in the free minute allowance for private ones. I use it for scheduled scripts that run on GitHub's servers, not mine.
- **Telegram Bot API**: Completely free. I use it for notifications instead of paying for SMS or Slack's paid tiers.
- **cron**: Built into Linux and macOS. I use it for local scripts that need to run on a schedule.

## A complete workflow: form to spreadsheet to message

This is the first automation I moved off a paid platform. It captures website form submissions, logs them, and alerts me.

### Step 1: Run n8n locally

I installed Docker on the laptop, then pulled and started n8n:

```bash
docker run -it --rm --name n8n -p 5678:5678 \
  -v ~/.n8n:/home/node/.n8n \
  n8nio/n8n
```

The workflow editor opens at `localhost:5678`. Because it is running on my own hardware, there are no execution limits.

### Step 2: Build the workflow

I created a new workflow with three nodes:

1. **Webhook** – Generates a unique URL (for example, `https://my-domain.com/webhook/form-submit`). I point my website's contact form to this URL.
2. **Google Sheets** – Appends a row to a spreadsheet. I authenticated using a Google service account, downloaded the JSON key, and shared the target spreadsheet with the service account's email address.
3. **Telegram** – Sends me a message with the submission details. I created a bot through @BotFather, copied the API token, and pasted my chat ID into the node.

The entire build took about 45 minutes the first time. Subsequent workflows using the same nodes take under ten minutes.

### Step 3: Make it reachable from the internet

Since the laptop is behind a home router, I set up a tunnel so the webhook URL is public. I use Cloudflare Tunnel (free tier) to forward a subdomain to `localhost:5678`. No open ports on my router, no static IP required.

### Step 4: Test and leave it

I submitted a test entry through the form. The row appeared in Google Sheets within two seconds, and my phone buzzed with the Telegram message. I left the laptop plugged in and running. It processes roughly 200 submissions per month at zero cost.

## Other zero-cost automations I run

Not everything needs a visual workflow engine. For simpler tasks, I use scripts.

**Daily export with GitHub Actions**

I have a Python script that pulls data from an API and saves a CSV to a repository. It runs every

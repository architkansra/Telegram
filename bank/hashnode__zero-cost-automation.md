# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Work

I stopped paying for automation when my monthly bill hit $49 for a single workflow that copied rows between two spreadsheets. That was the moment I rebuilt the same process using only free tiers and open-source tools. I have not paid for automation since.

Here is the stack I run, the exact workflow I use, and where it breaks down.

## The zero-cost stack

I combine four tools. None require a credit card to start, and none charge me for my current volume.

- **n8n (self-hosted)** – Visual workflow builder. I run it on a free cloud instance with always-free compute, so there is no monthly platform fee. It connects to dozens of services through nodes.
- **GitHub Actions** – Scheduled automation and webhook receivers. Free accounts receive 2,000 minutes of compute per month, which is more than enough for daily or hourly checks.
- **Google Apps Script** – Serverless JavaScript tied to a Google account. It can read and write Google Sheets, send emails, and respond to webhooks at no cost.
- **Telegram Bot API** – Free notifications and bot commands. I use it as a lightweight alert channel instead of paying for SMS or premium messaging.

## A concrete workflow: form to alert to sheet

This is the automation I run most often. It captures form submissions, logs them, and notifies me instantly.

**Step 1: Collect data**  
I create a Google Form. Responses land in a linked Google Sheet automatically. Cost: $0.

**Step 2: Trigger on submission**  
In the Google Sheet, I open Extensions > Apps Script and install a simple trigger on form submit. The script runs whenever a new response arrives.

**Step 3: Send a Telegram alert**  
The script creates a Telegram bot through BotFather, copies the API token, and sends an HTTP POST to `https://api.telegram.org/bot<TOKEN>/sendMessage` with the form data. My phone pings within seconds.

**Step 4: Archive and confirm**  
The same script appends a timestamp to a second sheet for archival and sends an automatic reply email using `MailApp.sendEmail()`. The submitter gets confirmation; I get a record.

Total monthly cost: $0. Total setup time: about one hour the first time, fifteen minutes to duplicate for a new form.

## Where I draw the line

Free tiers have ceilings. GitHub Actions stops after 2,000 minutes, Google Apps Script enforces daily quotas on email and triggers, and self-hosting n8n means I am responsible for uptime, backups, and security patches. If a workflow breaks at 2 a.m., there is no support ticket to open. I accept that trade-off because the cost savings are real, but I only automate non-critical tasks on this stack. Anything that must run without fail gets a paid backup.

## How to start without spending money

Pick one repetitive task that takes under five minutes and happens at least weekly. Build it in Google Apps Script first if you already use Google Workspace; it requires no server management. If you need visual branching and multiple app connections, deploy n8n on a free tier instance and connect it to your apps. Add GitHub Actions only when you need a schedule that Apps Script cannot handle.

Automation does not have to be a subscription. It just needs a trigger, an action, and the willingness to maintain it yourself.

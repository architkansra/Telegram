# Zero-cost automation

# Zero-Cost Automation: My $0 Stack

I run four automated workflows on hardware I already own, and none of them require a credit card. The total monthly cost is zero dollars. Here is exactly how I built it, what tools I use, and where it breaks.

## The rule

Before I pick a tool, I check three things:

1. Is there a self-hostable version?
2. Is there a permanent free tier, not a trial?
3. Can I move my data out if the service shuts down?

If the answer to any is no, I skip it. This rules out most "freemium" automation platforms that lock workflows behind a paywall after fourteen days.

## My toolset

**n8n** (self-hosted via Docker)  
I run n8n on an old laptop that stays plugged in at home. It connects to my email, my calendar, and a local folder. Because I host it myself, there is no per-execution fee. I use it for multi-step workflows, such as saving email attachments to a NAS and sending me a Telegram message when the transfer finishes.

**GitHub Actions**  
For scheduled tasks that need to run in the cloud, I use GitHub Actions. Free accounts receive 2,000 minutes of build time per month on private repositories. I use roughly 150 minutes a month for nightly checks, which leaves ample headroom.

**Python 3 + cron**  
On the same home laptop, I run small Python scripts through the system cron scheduler. One script renames and archives downloaded files every night at 2:00 AM. Another checks disk space and writes a log entry if usage passes 90 percent.

**Telegram Bot API**  
I created a bot through BotFather and use the API to send alerts to my phone. The API is free, and I hardcode my chat ID into the scripts so only I receive the messages.

## Concrete example: nightly backup verification

I wanted to know whether my backups actually completed without opening a dashboard every morning. Here is the workflow I built:

1. A GitHub Action runs at 03:00 UTC daily.
2. It pings my home server via SSH and checks the modification time of the latest backup folder.
3. If the folder is older than twenty-six hours, the action sends a Telegram alert: "Backup stale."
4. If everything is current, the action writes "OK" to a log file in the repository and exits.

Total setup time: about ninety minutes. Monthly cost: zero. Execution time: under two minutes per run.

## Concrete example: inbox triage

I use Google Apps Script, which is free with a Google account, to process a specific label in Gmail. The script:

- Searches for unlabeled messages from a particular sender.
- Extracts the invoice number from the subject line.
- Appends the number and date to a Google Sheet.
- Applies a "Processed" label and archives the thread.

I set a time-driven trigger to run every six hours. I stay well under the daily quota, and the sheet now contains three years of records without manual entry.

## Honest limitation

Zero-cost automation shifts the cost from money to time. When the home laptop loses power, my n8n instance stops and scheduled cron jobs skip their runs. There is no support team to email, no uptime guarantee, and no redundancy. If the Raspberry Pi's SD card corrupts, I restore from a backup image and rebuild the Docker container myself. For critical business processes, I would not rely solely on this setup; I use it for personal projects and non-critical reporting where a missed run is an inconvenience, not a crisis.

## What to avoid

- Free trials that convert to paid plans automatically.
- Cloud functions that

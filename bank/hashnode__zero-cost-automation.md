# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Work

I stopped paying for automation when my monthly bill hit $47 for a service that mostly moved rows between spreadsheets. I rebuilt the same logic using free tiers and self-hosted tools, and it has run without a subscription.

Here is the stack I rely on, the exact workflow I use most, and the trade-off you should accept before you start.

## The tools I actually use

**Google Apps Script.** Free with any Google account. I use it to watch a Gmail label, parse the sender and subject line, and append the data to a Google Sheet. The daily trigger quota is enough for low-volume personal workflows, and there is no credit card required.

**n8n self-hosted.** I run n8n on an old laptop using Docker. It connects Gmail, Google Sheets, and a Telegram bot without paying for a cloud workflow platform. The community node library covers most apps, and I can build multi-step logic visually instead of writing glue code.

**GitHub Actions.** For scripts that need to run on a schedule but do not justify a dedicated server. I have a Python script that checks a public API once per hour and pushes a message to a Discord webhook. The free tier allows 2,000 minutes per month for private repositories, which covers my use case.

**Telegram Bot API.** Free to create and use. I use it as the notification layer so I know when an automation succeeds or fails without checking dashboards.

**SheetDB or Airtable free tier.** When I need a simple database that accepts HTTP requests, I use the free tier of SheetDB to turn a Google Sheet into an API endpoint. Airtable’s free plan works if I need relational records and a usable UI.

## The workflow I run every week

Every Monday morning, a report arrives in my inbox as a CSV attachment. I used to download it, open it, and copy numbers into a tracking sheet. Now this happens automatically:

1. Gmail receives an email with the subject "Weekly Report" and a CSV attachment.
2. Google Apps Script detects the new message, downloads the attachment, and parses the CSV rows.
3. Apps Script sends each row as an HTTP POST to my SheetDB endpoint, which appends it to a master Google Sheet.
4. n8n watches that same SheetDB endpoint for new records. When it finds one, it formats a message and sends it to my Telegram channel.
5. If the Apps Script fails, GitHub Actions runs a backup Python script at 09:00 that checks the inbox directly and logs any missed rows to a separate sheet.

Setup took about three hours the first time. Now it runs without me touching it.

## Honest limitation

Free tiers break silently. A Google Apps Script quota reset, an n8n container crash after a power outage, or a GitHub Actions rate limit can stop your automation with no alert unless you build your own monitoring. I once lost three days of data because my laptop updated and restarted, killing the Docker container. You trade money for maintenance responsibility.

## How to start without spending money

Pick one repetitive task that takes under five minutes and happens at least once a week. Connect exactly two apps. Use Google Apps Script if both are in the Google ecosystem; use n8n if you need to bridge different services. Test it manually, then add a trigger. Do not try to automate your entire business on day one. Start with one workflow, confirm it survives a failure, and expand from there.

Zero-cost automation works, but only if you treat the free infrastructure as something you operate, not something you subscribe to and forget.

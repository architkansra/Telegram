# Zero-cost automation

# Zero-Cost Automation: My Setup for Running Repetitive Tasks for Free

I got tired of copying form submissions into spreadsheets by hand. I was also tired of checking the same three websites every morning to see if prices had dropped. Paying twenty-nine dollars a month for an automation platform just to move data between two free apps felt wrong, so I built a stack that costs zero dollars per month.

Here is what I actually run, with the specific tools, limits, and numbers I work within.

## The free tools I use

- **n8n** (self-hosted via Docker): visual workflow builder. I run it on an old laptop that stays on at my desk. No cloud subscription required.
- **GitHub Actions**: scheduled jobs that run on GitHub's servers. Free accounts get 2,000 minutes per month, which is more than enough for lightweight scripts.
- **Google Apps Script**: JavaScript-like environment tied to a Google account. Good for connecting Google Sheets, Gmail, and Drive without hosting anything.
- **Telegram Bot API**: free notifications. I created a bot through BotFather and use it to receive alerts when a workflow breaks or succeeds.
- **Python 3 with `requests`**: for scraping and API calls inside GitHub Actions.

## Workflow 1: Daily file backup

I have a folder on my laptop that changes every day. Instead of manually copying it to an external drive, I use a GitHub Action scheduled with `0 2 * * *` (every night at 02:00 UTC).

The action:
1. SSHs into my laptop.
2. Tars the folder.
3. Commits the archive to a private GitHub repository.
4. Keeps the last seven archives; older ones get deleted automatically.

The whole job takes about four minutes and uses roughly 300 MB of repository storage. If the laptop is off, the action fails and GitHub sends me an email. I check the private repo once a month to make sure the archives are actually there.

## Workflow 2: Price drop alert

I track one product page that updates irregularly. A Python script runs every twelve hours through GitHub Actions. It fetches the page, extracts the price with a CSS selector, and compares it to the last price I stored in a small JSON file inside the repo.

If the price drops by more than ten percent, the script sends me a Telegram message:

```
Price dropped: $89.00 → $72.00
Product: Wireless Mechanical Keyboard
Link: https://example.com/product
```

If there is no change, the action exits silently. Over three months, I have received four alerts. Each run costs nothing and takes under thirty seconds.

## Workflow 3: Form entries to spreadsheet

I run a simple contact form on a static site. When someone submits it, the form sends a webhook to a Google Apps Script I published as a web app. The script:

1. Receives the JSON payload.
2. Appends a row to a Google Sheet with timestamp, name, email, and message.
3. Sends me a Telegram notification with the name and email.

Google Apps Script has a quota of 100 triggers per day for personal accounts and 20,000 total executions per day. My form gets about fifteen submissions per month, so I am nowhere near the limit. The sheet serves as a searchable backup if my email inbox gets messy.

## Workflow 4: RSS to social cross-post

I maintain an RSS feed for my blog. Using n8n, I poll the feed every hour. When a new item appears, n8n:
1. Reads the title and link.
2. Checks if the link already exists in a Google Sheet (to prevent duplicates).
3. If new,

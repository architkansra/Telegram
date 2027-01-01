# Zero-cost automation

# Zero-Cost Automation: My Free-Tool Stack and One Honest Trade-Off

I run several automated workflows without paying a cent for software. Not a trial. Not a "forever free" plan that expires after three months. I mean tools that cost zero dollars as long as I stay within their public limits. Here is exactly what I use, how I put it together, and where it breaks down.

## The Core Stack

I rely on four tools that never ask for a credit card:

**GitHub Actions** — 2,000 free minutes per month for private repositories, unlimited for public ones. I use it to run scripts on a schedule or when code is pushed.

**Google Apps Script** — Built into every Google account. It runs JavaScript in Google’s cloud and can read/write Sheets, Gmail, Drive, and Calendar without any server setup.

**Telegram Bot API** — Completely free. I create a bot through @BotFather, get a token, and send messages to myself or a group using a simple HTTP request.

**n8n (self-hosted)** — The desktop app is free. I run it on an old laptop at home and connect services through a visual workflow editor.

## A Concrete Automation I Built

I wanted to know when a specific webpage changes so I can act quickly. I did not buy a monitoring service. Here is the exact setup:

1. I created a public GitHub repository.
2. I added a Python script (`check.py`) that fetches the page, hashes the HTML, and compares it to a stored hash in a text file.
3. If the hash differs, the script sends a POST request to my Telegram bot with the URL and a timestamp.
4. I added a `.github/workflows/monitor.yml` file that runs `check.py` every six hours using `schedule:`.
5. I committed the code. GitHub Actions runs it automatically.

Cost: $0.  
Runtime: About 30 seconds per execution.  
Monthly usage: Roughly 120 minutes out of my 2,000-minute allowance.

Another example: I use Google Apps Script to move Gmail messages labeled "Invoice" into a Google Sheet. The script triggers on a timer, grabs the sender, subject, and date, appends a row, and then removes the label so it does not process the same email twice. I wrote it in about 40 lines of JavaScript and deployed it from the browser.

## How I Connect the Pieces

Most of my zero-cost automations follow the same pattern:

- **Trigger:** A schedule (cron), a webhook, or an event in Google Workspace.
- **Logic:** A short script in Python or Google Apps Script.
- **Delivery:** Telegram, email via a free SMTP tier, or a write-back to a spreadsheet.

I avoid tools that charge per task once you cross a low threshold. If a platform offers 100 tasks per month and charges $20 for the 101st, I do not build mission-critical workflows on it. I keep the logic in code I control, and I use the free tier only for delivery.

## The Honest Limitation

Zero-cost automation costs time instead of money. When a free service changes its API, drops a feature, or rate-limits my IP, there is no support ticket to open. I have to debug it myself, often by reading documentation at odd hours. I also accept that free tiers can disappear or shrink without notice, so I never build a business-critical pipeline on a single free tool without a manual fallback. The trade-off is simple: I pay in maintenance hours to keep the dollar cost at zero.

# Zero-cost automation

# Building Zero-Cost Automation That Actually Runs

I stopped paying for automation when I realized a $19 monthly subscription was costing me $228 a year just to move data between two spreadsheets. I rebuilt the same workflow for zero dollars using tools already installed on my laptop. It has run without interruption through more cycles than I bother to count.

## The stack I actually use

You do not need a paid SaaS platform to automate repetitive work. My zero-cost stack consists of four pieces:

1. **Python 3** — free, preinstalled on most Linux and macOS systems, and a single download on Windows.
2. **cron** (Linux/macOS) or **Task Scheduler** (Windows) — the built-in job schedulers that come with the operating system.
3. **GitHub Actions** — free for public repositories and generous enough for private ones to handle nightly or weekly jobs without a credit card.
4. **Google Apps Script** — free with any Google account, useful for pushing data into Sheets or sending email without managing a server.

If you want a visual workflow builder, self-hosting **n8n** through Docker keeps the cost at zero, though you still need a machine to run it.

## A concrete example: price monitor

I built a script that checks a product page once every 30 minutes and emails me when the price drops below a threshold. The entire script is about 60 lines.

```python
import requests
from bs4 import BeautifulSoup
import smtplib
import json

URL = "https://example-store.com/product-page"
THRESHOLD_FILE = "price_threshold.json"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

with open(THRESHOLD_FILE) as f:
    config = json.load(f)

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")
price_element = soup.select_one(".price")
current_price = float(price_element.text.replace("$", "").replace(",", ""))

if current_price <= config["target_price"]:
    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(config["email"], config["app_password"])
        message = f"Subject: Price Alert\n\nThe price is now ${current_price}."
        server.sendmail(config["email"], config["alert_email"], message)
```

To run it on a schedule, I added this line to my crontab:

```
*/30 * * * * /usr/bin/python3 /home/user/price_monitor.py >> /home/user/monitor.log 2>&1
```

The `>>` part appends every run’s output and errors to a log file, so if something breaks I can see exactly when and why.

## Moving data between Google Sheets

For workflows that live inside Google Workspace, Apps Script removes the need for a separate server. I wrote a function that pulls rows from one spreadsheet, filters them by status, and copies matching rows to a second spreadsheet. The trigger is set inside the Apps Script editor to run hourly. It costs nothing, and the execution logs are visible directly in the editor.

If you need to trigger the script from outside Google, you can deploy it as a web app and call the URL from a GitHub Action or a cron job on your machine.

## The honest limitation

Zero-cost automation means you own the uptime. If your laptop is closed, asleep, or turned off, a local cron job will not run. GitHub Actions solves the always-on problem, but it is designed for discrete jobs triggered by events or schedules, not for continuous polling. If you need a script to run every minute around the clock, you need a dedicated device such

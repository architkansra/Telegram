# Zero-cost automation

# Zero-Cost Automation: A Free-Tier Stack That Runs Itself

I used to spend forty minutes every weekend copying numbers from one dashboard into a spreadsheet, then emailing the file to three people. I wrote a Python script that does the same job in thirty seconds, and I have not paid a cent to run it. The trick is not finding one magic tool. It is layering free tiers and open-source software so that if one service changes its pricing, the whole pipeline does not collapse.

## The rules I follow

Before I automate anything, I check three conditions. First, the tool must have a permanent free tier or a self-hostable open-source version. Second, I should not need a credit card to sign up. Third, if the automation breaks at 2 a.m., I must be able to read the logs and fix it myself without opening a support ticket.

If a service fails any of those tests, I do not use it for core logic. I might use it for a convenience feature, but never for the part that moves money or data.

## The stack I actually use

Here is the specific combination that has kept my personal automations running at zero cost.

**GitHub Actions** — I host small scripts in private repositories and trigger them on a schedule. My account includes 2,000 free minutes per month, which is enough for a daily job that runs for under two minutes. I use it for backups, report generation, and API polling.

**Google Apps Script** — For anything touching Google Sheets, Gmail, or Drive, I write a serverless script inside the Google ecosystem. It is free for standard use, and the daily trigger runs on Google's infrastructure, not mine.

**n8n (self-hosted)** — When I need a visual workflow with conditional logic, I run n8n in a Docker container on a Raspberry Pi I already own. The community version is free. I only pay the electricity cost of the device, which was already running for other tasks.

**Python + cron** — On a small VPS or even an old laptop, a simple Python script plus a cron entry handles file conversion, CSV merging, and folder cleanup. This costs nothing beyond the hardware I already maintain.

**Telegram Bot API** — I use a free Telegram bot to receive alerts when an automation fails. Sending messages through the Bot API is free, and I can route critical errors to my phone without building a custom notification service.

## A concrete example: daily website monitor

Here is a step-by-step automation I built and still run. It checks whether a page is online and sends me a Telegram message if it goes down.

**Step 1: Create the bot.**  
I messaged the BotFather on Telegram, created a new bot, and copied the API token. I then started a chat with my bot and used the `getUpdates` endpoint once to find my chat ID.

**Step 2: Write the checker script.**  
I saved this as `monitor.py` in a GitHub repository:

```python
import requests
import os

URL = os.environ.get("TARGET_URL")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

try:
    response = requests.get(URL, timeout=10)
    if response.status_code != 200:
        raise Exception(f"Status code {response.status_code}")
except Exception as error:
    message = f"⚠️ {URL} is down: {error}"
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": message}
    )
```

**Step 3: Add the GitHub Actions workflow.**  
I created `.github/workflows/monitor.yml`:

```yaml

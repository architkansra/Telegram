# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Repetitive Tasks

I automate everything that repeats more than twice a month. Not because I enjoy writing YAML at midnight, but because manual repetition is a tax on attention. Over the last few years I have built a zero-cost automation stack that handles file syncing, website monitoring, and simple data pipelines without a single paid subscription.

Here is exactly how I do it, what I use, and where it breaks down.

## The Tools I Actually Use

I do not chase new no-code platforms. I stick to tools with generous free tiers and open-source self-hosting options.

**GitHub Actions**
I run scheduled scripts in public repositories. GitHub Actions provides free compute minutes for public repos, which is enough for lightweight jobs that run a few times per day. I store secrets—API keys, passwords, tokens—in the repository settings under Secrets and variables, never in the code.

**Python 3**
Every automation script I write is Python. It reads well, installs everywhere, and has libraries for almost anything. I use `requests` for HTTP calls, `smtplib` for email, and `schedule` or cron syntax for timing.

**n8n (self-hosted)**
When I need a visual workflow instead of code, I self-host n8n using Docker on a small VPS I already pay for for other projects. The software itself is free under a fair-code license, and I only pay for the server, which I would run anyway. If you do not have a VPS, you can run it locally on a Raspberry Pi or an old laptop.

**Google Apps Script**
For tasks tied to Google Sheets, Gmail, or Drive, I write Apps Script directly in the browser. It runs on Google's servers, requires no infrastructure, and has a daily quota that covers personal use.

## A Concrete Example: Website Change Monitor

I monitor a pricing page that updates irregularly. Instead of checking it manually, I run a 42-line Python script every six hours.

The script does this:
1. Fetches the target URL with `requests`.
2. Extracts the price element using `BeautifulSoup`.
3. Compares the current price to the last saved price in a JSON file.
4. Sends me an email via SMTP only if the price changed.

Here is the simplified structure:

```python
import requests
from bs4 import BeautifulSoup
import smtplib
import json
import os

URL = os.environ["TARGET_URL"]
EMAIL_USER = os.environ["EMAIL_USER"]
EMAIL_PASS = os.environ["EMAIL_PASS"]

def get_price():
    response = requests.get(URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    element = soup.select_one(".price")
    return element.text.strip() if element else None

def send_email(subject, body):
    with smtplib.SMTP_SSL("smtp.example.com", 465) as server:
        server.login(EMAIL_USER, EMAIL_PASS)
        server.sendmail(EMAIL_USER, EMAIL_USER, f"Subject: {subject}\n\n{body}")

def main():
    try:
        with open("last_price.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"price": None}

    current = get_price()

    if current and current != data["price"]:
        send_email("Price Changed", f"The new price is {current}")
        with open("last_price.json", "w") as f:
            json.dump({"price": current}, f)

if __name__ == "__main__":
    main()
```

To schedule it, I add a GitHub Actions workflow file:

```yaml
name: Price Check
on:
  schedule:
    - cron

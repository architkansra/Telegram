# Zero-cost automation

# Zero‑Cost Automation: Building Repetitive Workflows Without Spending a Dime

Automation is usually associated with pricey software or cloud credits. In practice, most repetitive tasks can be automated for free using a handful of open‑source tools, browser extensions, and built‑in operating‑system features. Below is a step‑by‑step guide to set up a fully functional, zero‑cost automation stack that runs on any machine you own.

---

## 1. Identify the Repetitive Task

Start by mapping out the exact workflow you want to automate. For illustration, I’ll use a common scenario: **daily data extraction from a web page, cleaning the data, and emailing a summary**. The steps are:

1. Open the target website.
2. Scrape the table of interest.
3. Convert the scraped HTML to CSV.
4. Apply a simple filter (e.g., keep rows where “Status” ≠ “Inactive”).
5. Send an email with the resulting CSV attached.

---

## 2. Tools & Their Zero‑Cost Nature

| Tool | Why It’s Free | Primary Role |
|------|---------------|--------------|
| **Python 3** | Open‑source, bundled with most OSes | General scripting |
| **BeautifulSoup + Requests** | Python packages, MIT‑licensed | Web scraping |
| **Pandas** | Open‑source | Data manipulation |
| **SendGrid (free tier)** | 100 emails/month free | Email delivery |
| **GitHub Actions** | Free CI/CD for public repos | Scheduling the script |
| **Cron (Linux/macOS)** or **Task Scheduler (Windows)** | Built‑in | Local scheduling |
| **VS Code** | Open‑source | Code editor |
| **Google Chrome** (or any browser) | Free | Browser automation (optional) |

> **Honest limitation:** The free tier of SendGrid limits you to 100 emails per month. If you need more, you’ll have to switch to a paid plan or use a different SMTP provider.

---

## 3. Write the Script

Below is a minimal, self‑contained Python script (`daily_report.py`) that performs all five steps.

```python
#!/usr/bin/env python3
import requests
from bs4 import BeautifulSoup
import pandas as pd
import smtplib
from email.message import EmailMessage
import os

# 1. Scrape
URL = "https://example.com/daily-stats"
resp = requests.get(URL, timeout=10)
soup = BeautifulSoup(resp.text, "html.parser")
table = soup.find("table", id="stats")
df = pd.read_html(str(table))[0]          # Convert table to DataFrame

# 2. Clean
df_clean = df[df["Status"] != "Inactive"]

# 3. Export
csv_path = "/tmp/daily_report.csv"
df_clean.to_csv(csv_path, index=False)

# 4. Email
SMTP_SERVER = "smtp.sendgrid.net"
SMTP_PORT = 587
API_KEY = os.getenv("SENDGRID_API_KEY")   # Set this in your environment

msg = EmailMessage()
msg["Subject"] = "Daily Stats Report"
msg["From"] = "noreply@example.com"
msg["To"] = "manager@example.com"
msg.set_content("Please find the attached daily statistics.")

with open(csv_path, "rb") as f:
    msg.add_attachment(f.read(), maintype="text", subtype="csv",
                       filename="daily_report.csv")

with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as smtp:
    smtp.starttls()
    smtp.login("apikey", API_KEY)
    smtp.send_message(msg)

print("Report sent successfully.")
```

### Quick Tips

- **Dependencies**: `pip install beautifulsoup4 requests pandas`
- **Environment variables**: Store your SendGrid API key in a `.env` file or your shell profile.
- **Testing**: Run the script locally to confirm the CSV looks right before automating.

---

## 4. Schedule the Script

### Option A: Local Scheduler (Cron / Task Scheduler)

#### Linux/macOS (Cron)

```bash
# Edit crontab
crontab -e

# Add a line to run at 6 AM every day
0 6 * * * /usr/bin/python3 /path/to/daily_report.py >> /var/log/daily_report.log 2>&1
```

#### Windows (Task Scheduler)

1. Open **Task Scheduler** → **Create Basic Task**.
2. Name: *Daily Report*.
3. Trigger: **Daily** → Start time 6:00 AM.
4. Action: **Start a program** → Program/script: `python`  
   Add arguments: `C:\path\to\daily_report.py`.
5. Finish and ensure the task runs under an account with internet access.

### Option B: GitHub Actions (For Public Repos)

Create `.github/workflows/daily.yml`:

```yaml
name: Daily Report

on:
  schedule:
    - cron: '0 6 * * *'   # 6 AM UTC

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: 3.12
      - name: Install deps
        run: pip install beautifulsoup4 requests pandas
      - name: Run script
        env:
          SENDGRID_API_KEY: ${{ secrets.SENDGRID_API_KEY }}
        run: python daily_report.py
```

> **Trade‑off**: GitHub Actions free minutes are limited to 2,000 per month. For a single daily job, this is more than enough.

---

## 5. Verify and Monitor

- **Logs**: Keep a simple log file (`/var/log/daily_report.log`) or use GitHub Actions’ built‑in logs.
- **Email Confirmation**: The script prints a message; you can also add a second email to yourself on failure.
- **Health Check**: Add a tiny health endpoint (e.g., a local Flask app) that reports status; monitor it via a free uptime checker.

---

## 6. Scale Gradually

Once the basic workflow is stable, you can extend it:

- **Multiple URLs**: Loop over a list of sites.
- **Advanced filtering**: Use Pandas `query()` or `apply()` for complex logic.
- **Slack notifications**: Replace the email with a webhook call (Slack offers a free tier with 10,000 messages/month).

Each extension keeps costs at zero unless you hit the limits of the free tiers mentioned earlier.

---

## 7. Final Thoughts

Zero‑cost automation is achievable because most of the heavy lifting can be done with open‑source software and free cloud services. The key is to:

1. **Start small** and validate each component.
2. **Keep the stack minimal** to reduce maintenance overhead.
3. **Leverage free tiers wisely** and be aware of their limits.

By following this guide, you’ll have a robust, repeatable workflow that saves hours of manual effort—without opening your wallet.

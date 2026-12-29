# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for SaaS

I needed to move data between an email inbox, a spreadsheet, and a team chat tool without adding another monthly subscription. After testing several free tiers and open-source options, I built a stack that runs entirely on $0. Here is the exact setup I use, including the one trade-off I accept.

## The stack I actually run

I combine three tools that cost nothing when used within their free limits:

1. **Python 3** – already free on Linux and macOS, and a free download on Windows. I use it for the heavy lifting: parsing files, calling APIs, and transforming data.
2. **GitHub Actions** – the free tier includes enough monthly minutes to run small automation jobs on a schedule. I use it as the trigger and the compute environment.
3. **Google Apps Script** – free with any Google account. I use it as a lightweight glue layer when I need to read or write Google Sheets without managing a database.

I do not pay for a VPS, a low-code platform, or a middleware subscription.

## A concrete workflow: email to chat

The automation I run most often watches a specific email inbox for CSV attachments, summarizes the data, and posts the result to a Slack channel.

### Step 1: Write the Python script

I save this as `process.py` in a private GitHub repository:

```python
import imaplib
import email
import pandas as pd
import io
import os
import requests

IMAP_SERVER = os.getenv("IMAP_SERVER")
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK")

mail = imaplib.IMAP4_SSL(IMAP_SERVER)
mail.login(EMAIL_USER, EMAIL_PASS)
mail.select("inbox")

status, messages = mail.search(None, 'UNSEEN')
for num in messages[0].split():
    status, data = mail.fetch(num, "(RFC822)")
    msg = email.message_from_bytes(data[0][1])

    for part in msg.walk():
        if part.get_content_maintype() == "multipart":
            continue
        if part.get("Content-Disposition") is None:
            continue

        filename = part.get_filename()
        if filename and filename.endswith(".csv"):
            payload = part.get_payload(decode=True)
            df = pd.read_csv(io.BytesIO(payload))
            total = df.select_dtypes(include="number").sum().sum()
            rows = len(df)

            message = {
                "text": f"*New CSV processed*\nFile: {filename}\nRows: {rows}\nNumeric sum: {total}"
            }
            requests.post(SLACK_WEBHOOK, json=message)
            mail.store(num, "+FLAGS", "\\Seen")

mail.logout()
```

This script connects via IMAP, looks only at unread messages, extracts the first CSV attachment, counts rows and sums numeric columns, then sends a short message to Slack. It finishes in roughly 12 seconds.

### Step 2: Store secrets

I never hardcode passwords. In the GitHub repository settings, under **Secrets and variables > Actions**, I add:

- `IMAP_SERVER`
- `EMAIL_USER`
- `EMAIL_PASS`
- `SLACK_WEBHOOK`

For email, I use an app-specific password rather than my main account password, because most providers block raw IMAP logins from automation scripts unless two-factor authentication and app passwords are configured.

### Step 3: Schedule it with GitHub Actions

I create `.github/workflows/automation.yml`:

```yaml

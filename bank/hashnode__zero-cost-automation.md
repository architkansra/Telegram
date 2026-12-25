# Zero-cost automation

` tool.
3. Uploads the PNG to a free image host via its API.

Example code snippet:
```python
import os, subprocess, requests

API_KEY = "YOUR_API_KEY"
UPLOAD_URL = "https://api.example.com/upload"

for filename in os.listdir("/home/me/incoming"):
    if filename.endswith(".pdf"):
        png_name = filename.replace(".pdf", ".png")
        subprocess.run(["pdftoppm", "-png", filename, png_name])
        with open(png_name, "rb") as f:
            files = {"file": f}
            headers = {"Authorization": f"Bearer {API_KEY}"}
            requests.post(UPLOAD_URL, files=files, headers=headers)
        os.remove(png_name)
```

## Schedule the automation
- With **cron**, I add a line: `0 * * * * /usr/bin/python3 /home/me/automation.py`. This runs the script at minute zero of every hour.
- In **GitHub Actions**, I define a workflow file:
```yaml
name: Hourly Automation
on:
  schedule:
    - cron: '0 * * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install requests pillow
      - name: Run script
        run: python automation.py
```
Both approaches cost nothing beyond the electricity of the machine.

## Test and verify
I run the script manually once, check the output files, and confirm that the upload succeeded by viewing the image URL. I also set up a simple log file that records each execution timestamp and any error messages.

## One honest limitation
The free tiers impose rate limits; for high‑volume tasks I may hit the 100‑task monthly cap on Zapier or the API request quota on the image host. This forces me to batch work or monitor usage manually, which is a trade‑off between convenience and reliability.

## Conclusion
Zero‑cost automation is achievable by combining freely available tools with a few lines of code. The main advantage is eliminating recurring subscription fees, while the limitation is the need to watch for rate limits and occasional manual intervention. This approach works whether the article is read tomorrow or months later.

# Zero‑Cost Automation

## Overview
I automate repetitive tasks without spending any money. The system relies on free tools and simple scripts that run on my own machines or in the cloud.

## Identify the task
I look for any manual step that repeats: sending a daily email summary, moving files between folders, updating a spreadsheet, or posting content to social platforms. I write the task in a single sentence.

## Choose a free tool
- **GitHub Actions**: free for public repos and limited private usage. I create a workflow that triggers on a schedule.  
- **cron** on a personal Linux VM: runs a Bash script every hour.  
- **Google Apps Script**: free with a Google account, can read and write Google Sheets.  
- **n8n (self‑hosted)**: open source workflow engine, runs on a cheap VPS or locally.  
- **Zapier free tier** (100 tasks per month) – I stay within limits.  

## Build the script
I write a short Python script that:
1. Checks a folder for new PDFs.  
2. Converts each PDF to a PNG using the free `pdftoppm` utility.  
3. Uploads the PNG to a free image host via its API.  

Example code snippet:
```python
import os, subprocess, requests

API_KEY

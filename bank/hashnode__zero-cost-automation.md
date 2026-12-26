# Zero-cost automation

# Zero-Cost Automation: A Hands-On Guide

I discovered a way to automate tasks without paying a cent. The approach relies on free tiers of popular developer platforms and a few simple scripts.

## The Setup

1. **Create a GitHub repository** – I named it `zero-cost-automation`. The repo can be public or private; the free tier supports both.

2. **Add a workflow file** – Inside `.github/workflows`, I created `automation.yml` with the following minimal content:

   ```yaml
   name: Run daily task
   on:
     schedule:
       - cron: '0 * * * *'   # triggers at minute 0 of every hour
   jobs:
     build:
       runs-on: ubuntu-latest
       steps:
         - uses: actions/checkout@v3
         - name: Install dependencies
           run: |
             python -m pip install --upgrade pip
             pip install requests google-api-python-client
         - name: Execute script
           env:
             GOOGLE_APPLICATION_CREDENTIALS: ${{ secrets.GOOGLE_CREDS }}
           run: python script.py
   ```

   The `schedule` trigger fires automatically, so no manual start is needed.

3. **Write the script** – `script.py` pulls data from a public RSS feed, formats it, and writes a row to a Google Sheet using the Google Sheets API. The script is only 35 lines and uses the free quota of the API.

4. **Configure secrets** – In the repository settings, I added a secret called `GOOGLE_CREDS` containing a JSON key from a service account with edit rights to the target sheet. This keeps credentials out of the code.

5. **Test the workflow** – I manually triggered the workflow once. The run logged “Success” and a new row appeared in the sheet, confirming the end‑to‑end flow.

## Concrete Numbers

- **GitHub Actions**: 2,000 minutes per month are free for public repos; my workflow uses less than 30 minutes per run, well within the limit.
- **Google Sheets API**: The free tier allows 500,000 read/write operations per day; my script performs a single write per run, so usage is negligible.
- **Python dependencies**: All packages are open source and installable via pip at no cost.

## One Honest Limitation

The free GitHub Actions minutes are shared across all workflows in the account. If I add heavy processing tasks, the minute budget can be exhausted quickly, forcing me to either pause automation or upgrade to a paid plan. This trade‑off means the solution works best for lightweight, periodic jobs.

## Why It Works

All components are free, open, and widely documented. The only cost is the time spent setting up the repository and writing the script. Once in place, the workflow runs automatically, requiring no further attention.

If you need a similar zero‑cost pipeline, start with a GitHub repo, add a schedule trigger, and use a language you already know. The combination of free CI minutes and free API quotas provides a reliable, self‑sustaining automation loop that persists regardless of market changes or seasonal trends.

# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I built a zero‑cost automation pipeline that moves data between services without paying a cent. The system runs continuously, reacts to triggers, and stores results in a spreadsheet — all using free tools and open‑source scripts.

## 1. Define the task
My use case: fetch the latest entry from a public RSS feed and append a row to a Google Sheet. The same pattern can be adapted to webhook alerts, form submissions, or any periodic data pull.

## 2. Choose a free trigger
I use **GitHub Actions** scheduled workflows.  
- Create a new workflow file in `.github/workflows/`.  
- Set the `on.schedule` timer to run every **5 minutes** (`cron: "*/5 * * * *"`).  
- This uses the free tier for public repositories; the limit is generous enough for low‑volume tasks.

## 3. Set up the environment
- Store the Google Sheet **API token** as a **GitHub secret** named `GSHEET_TOKEN`.  
- Add the **RSS feed URL** as a secret called `RSS_URL`.  
- The workflow runs on the default Ubuntu runner, which is free for public repos.

## 4. Write the script
I use a short Python script (≈30 lines) that:
1. Calls the RSS URL with `requests`.  
2. Parses the XML using `feedparser`.  
3. Extracts the title, link, and publication date.  
4. Sends a `POST` request to the Google Sheets **append** endpoint, including the token in the `Authorization` header.

The script is saved as `fetch_and_append.py` in the repository root. No external dependencies beyond the two libraries, both installable via `pip install requests feedparser`.

## 5. Run the script in the workflow
```yaml
name: RSS to Sheet

on:
  schedule:
    - cron: "*/5 * * * *"

jobs:
  fetch:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install requests feedparser

      - name: Run script
        env:
          GSHEET_TOKEN: ${{ secrets.GSHEET_TOKEN }}
          RSS_URL: ${{ secrets.RSS_URL }}
        run: python fetch_and_append.py
```

## 6. Verify and monitor
- The workflow logs appear in the Actions UI; each run shows the number of rows appended.  
- I set up a simple **GitHub notification** (via email) for failure events, so I’m alerted without any paid monitoring service.

## 7. Real‑world numbers
- **Frequency:** 5‑minute interval → ~288 runs per day.  
- **Cost:** $0 (free GitHub Actions minutes, free Google Sheets API usage within generous quotas).  
- **Latency:** Data appears in the sheet within minutes of the feed update.

## 8. One honest limitation
The free GitHub Actions tier caps the total **runtime minutes** per month for public repositories (currently 2,000 minutes). If the task requires a higher frequency (e.g., every minute), the monthly minute budget may be exceeded, causing the workflow to pause until the next month. To avoid this, I could self‑host the runner on an always‑free cloud VM, but that introduces the need to manage the machine yourself.

## 9. Summary
Zero‑cost automation is achievable by combining a free CI/CD platform, a lightweight scripting

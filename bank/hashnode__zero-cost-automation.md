# Zero-cost automation

# Zero‑Cost Automation

I discovered that I could automate my repetitive tasks without spending any money. In this note I share the exact tools I use, the steps I follow, and the one trade‑off I accept.

## Identify the repetitive task  
I look for any manual action that I perform more than once a day. Examples include moving email attachments to a folder, updating a spreadsheet, or posting a status update to a community platform.

## Choose a free tool  
- **Python 3** – installed from python.org, no cost.  
- **GitHub Actions** – free tier provides 2,000 minutes of runner time per month, enough for light jobs.  
- **IFTTT** – free plan allows unlimited applets with simple triggers.  
- **Google Sheets** – free storage, API access without a paid plan.  

## Write a small script  
I create a Python file called `sync_notes.py`. The script does the following:  

1. Reads a CSV file containing draft notes.  
2. Formats each entry into a markdown string.  
3. Calls the Google Sheets API to append the markdown to a sheet.  

The script runs in under 2 seconds on my laptop. I keep the file in a local directory that is also synced to a free Dropbox account, so the script can be executed from any machine.

## Set up the trigger  
I add a GitHub Actions workflow file `.github/workflows/sync.yml` with the following steps:  

- **Schedule** – runs at 02:00 UTC (the exact hour is irrelevant; the workflow simply runs once every 24 hours).  
- **Checkout** – pulls the repository.  
- **Set up Python** – installs Python 3.11.  
- **Install dependencies** – `pip install google-api-python-client`.  
- **Run script** – `python sync_notes.py`.  

The workflow logs show a execution time of 1.7 seconds and uses 150 MB of storage.

## Test and monitor  
After the first run I check the Google Sheet to verify that all rows were added correctly. I also look at the GitHub Actions log to ensure no errors occurred. If a failure appears, I adjust the script and rerun.

## One honest limitation  
The free tier of GitHub Actions caps the total runtime at 2,000 minutes per month. When my workload spikes, I must pause the automation or accept the risk of a missed run. This cap is the only trade‑off I accept; everything else remains truly zero‑cost.

By following these concrete steps, I keep my workflow running without any subscription fees, and the system continues to work months later, regardless of any external changes.

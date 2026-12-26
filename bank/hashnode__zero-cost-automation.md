# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I started automating repetitive chores without spending a dime. The core idea is to stitch together free services that already exist, then let them run on a schedule that costs nothing.

## 1. Pick a free trigger
- I created a GitHub repository and added a simple **cron** workflow file (`.github/workflows/daily.yml`).  
- The file contains a single line: `on: schedule: - cron: '0 0 * * *'` which fires at midnight UTC every day.  
- No paid scheduler is needed; GitHub Actions provides unlimited public runs for free.

## 2. Write the automation script
- I wrote a Python script (`fetch_data.py`) that pulls data from a public API, processes it, and appends a row to a Google Sheet.  
- The script uses the `requests` library (installed via `pip`) and the Google Sheets API accessed through a service‑account JSON key stored as a GitHub secret named `GSHEET_KEY`.  
- The script runs in under 5 seconds on the free GitHub runner.

## 3. Connect the pieces
- In the workflow, the first step checks out the repository.  
- The second step sets up Python (`actions/setup-python`).  
- The third step installs dependencies (`pip install -r requirements.txt`).  
- The fourth step runs the script (`python fetch_data.py`).  
- The final step writes the result to the sheet using a small helper that authenticates with the secret key.

## 4. Verify and iterate
- After the first run, I inspected the Google Sheet and confirmed the row was added correctly.  
- I added a simple log line (`print("Run completed")`) to the script so I can see execution status in the GitHub Actions logs.  
- The whole setup cost $0 and required only a few minutes to configure.

## 5. One honest limitation
- The free GitHub Actions tier caps the total number of minutes per month for public repositories; high‑frequency tasks may hit this ceiling, forcing a trade‑off between frequency and reliability.  

## Conclusion
Zero‑cost automation is achievable by leveraging openly available tools, a free code host, and a lightweight script. The approach scales as long as you stay within the free limits, and the only real constraint is the modest runtime quota provided by the free tier. This blueprint lets anyone automate without spending money, using concrete steps and tools that remain effective regardless of when the article is read.

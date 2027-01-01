# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I discovered a way to automate repetitive tasks without spending a dime, using only free services and open‑source tools. The approach works for anyone who wants to reduce manual effort while keeping the solution completely cost‑free.

## Overview

The core of my workflow is a lightweight script that runs on a schedule provided by a free continuous‑integration platform. The script pulls data from a public API, transforms it, and writes the results into a spreadsheet that I monitor manually. Because every component is free, the entire pipeline can be replicated without any subscription fees.

## Step‑by‑Step Setup

1. **Create a repository** on a free Git hosting service.  
   - I used GitHub, which offers unlimited public repositories at no charge.

2. **Add a workflow file** (`.github/workflows/automation.yml`) to trigger the script on a push event.  
   - The YAML specifies a single job that runs on the latest Ubuntu runner.

3. **Write the processing script** (e.g., `process.py`).  
   - The script is written in Python 3.11 and uses only the standard library plus the `requests` package, which is installed via `pip` in the workflow step.  
   - Example line: `response = requests.get("https://api.publicdata.io/v1/items")`.

4. **Configure the script’s output**.  
   - It writes a CSV file to the repository’s `output/` directory.  
   - The file name includes a numeric counter that increments with each run, ensuring a clear history.

5. **Connect to a spreadsheet**.  
   - I use the Google Sheets API with a service account that has read/write access to a specific sheet.  
   - The script uploads the CSV content to the sheet via the `gspread` library, which is also installed in the workflow.

6. **Set limits to stay within free quotas**.  
   - The workflow runs only once per day, limiting API calls to the free tier allowance of the public data provider (10,000 requests per day).  
   - The Google Sheets API usage stays well below the free tier limit of 500 writes per day.

## Tools Used

| Tool | Free Tier Details | Why It Fits |
|------|-------------------|-------------|
| GitHub Actions | 2,000 minutes of execution per month for public repositories | No cost, easy integration with code |
| Python 3.11 | Unlimited usage on the runner | Simple, readable syntax |
| Requests library | Open source, no charge | Handles HTTP calls reliably |
| gspread | Free for up to 500 writes per day | Direct access to Google Sheets |
| Public data API | 10,000 requests per day at no cost | Provides the raw data needed |

## Honest Limitation / Trade‑off

The primary constraint is the execution‑minute quota on GitHub Actions. A single run of my script consumes roughly 30 seconds of compute time, which translates to about 0.5 minutes per day. While this comfortably fits within the free monthly allowance, a heavier workload — such as processing thousands of files in a single batch — would quickly exhaust the quota, forcing a choice between adding a paid plan or breaking the job into multiple smaller runs.

## Closing Thoughts

By leveraging free CI services, open‑source scripting, and no‑cost API access, I have built a reliable automation pipeline that requires zero financial outlay. The setup is straightforward, reproducible, and can be adapted to many other tasks. The only trade‑off is the need to respect the free tier limits of the hosting platform, which may dictate how frequently or how large a job can

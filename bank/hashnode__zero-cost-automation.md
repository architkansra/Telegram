# Zero-cost automation

# Zero-Cost Automation

I built a zero‑cost automation pipeline that runs without any subscription fees. The system uses only free tools and runs on a personal laptop or a free cloud account.

## Core components

- **Google Apps Script** – I write short JavaScript snippets that interact with Google Sheets, Gmail, and Drive. The script runs on Google’s servers, so no local machine is required.
- **IFTTT free plan** – I create applets that fire when a new RSS item appears or when a webhook is triggered. Each applet executes a URL request that starts a downstream script.
- **GitHub Actions (free tier)** – I define workflows that run on a schedule (e.g., every 6 hours). The workflow pulls data, processes it with a Python script, and pushes results back to a Google Sheet.
- **Node‑RED (Docker‑free)** – I run Node‑RED locally using Docker, which is included with most Linux installations. I wire together HTTP requests, data transforms, and email alerts without paying for a server.

## Step‑by‑step workflow

1. **Set up a Google Sheet** as the central data store. I create columns for “input”, “status”, and “output”.
2. **Create an IFTTT applet**: when a new RSS entry is published, the applet sends a webhook to a GitHub Action endpoint.
3. **Define a GitHub Action workflow**:
   - Trigger: `schedule` with a cron expression (e.g., `0 */6 * * *`).
   - Step 1: `curl` the webhook URL to fetch the latest RSS data.
   - Step 2: Run a Python script that parses the data, writes selected fields to the Google Sheet, and updates the “status” column.
   - Step 3: If the script finishes without error, send an email via Gmail using a second Apps Script function.
4. **Node‑RED flow** (optional): I add a flow that monitors the Google Sheet for rows marked “needs review”. When such a row appears, Node‑RED sends a Slack webhook (free tier) to notify me.

## Concrete numbers and tools

- I run the Python script on a free GitHub Action runner; each run consumes less than 100 MB of RAM.
- The Apps Script functions execute within Google’s free quota, which allows up to 90 minutes of runtime per day.
- IFTTT free plan permits 3 applets and 1500 triggers per month; I stay well below that limit.
- Node‑RED runs on my laptop; CPU usage averages 5 % during idle periods.

## Honest limitation

The biggest trade‑off is the reliance on free tiers that impose usage caps. If a workflow exceeds the allowed number of runs or the allotted execution time, it stops until the quota resets. I mitigate this by keeping each step lightweight and monitoring the logs regularly.

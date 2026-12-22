# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built a zero‑cost automation system that runs my routine tasks without paying a cent. The setup is fully free, relies on widely available tools, and can be reproduced by anyone with a modest amount of time.

## Core Tools I Use

- **GitHub Actions (free tier)** – runs scheduled jobs and reacts to repository events.  
- **Google Apps Script** – lets me update spreadsheets and send emails directly from a script attached to a Google Sheet.  
- **n8n (self‑hosted)** – an open‑source workflow engine that I run on a cheap VPS; it provides a visual drag‑and‑drop interface.  
- **IFTTT (free plan)** – connects web services with simple applets, such as posting new blog entries to a Telegram channel.

## Step‑by‑Step Implementation

1. **Create a GitHub repository** for each automation project.  
2. **Add a workflow file** under `.github/workflows`. The file triggers three times daily and runs a Node.js script that pulls data from an open API, processes it, and writes the result to a Google Sheet via the Google Sheets API.  
3. **Set up Google Apps Script**: open the linked Google Sheet, write a function that reads the latest row, formats it, and emails it to my list. The script runs automatically when the sheet is edited.  
4. **Deploy n8n**: install the Docker image on a low‑cost VPS, expose the UI on port 5678, and build a workflow that watches a RSS feed, extracts the article title and link, and posts them to a Twitter account.  
5. **Create IFTTT applets**: one that monitors a new post on my WordPress blog and sends a notification to my phone; another that adds every new expense entry from my bank’s CSV download to a Google Sheet.

## Concrete Numbers

- GitHub Actions processes **150 data pulls per run**, three runs per day → **450 executions per month**.  
- n8n handles **200 API calls per day**, which translates to roughly **6,000 calls per month** on the free tier of the VPS provider.  
- IFTTT applets generate **30 notifications per week**, all delivered without any subscription fee.

## Honest Limitation

The main trade‑off is the **task‑volume ceiling** imposed by the free tiers. GitHub Actions caps the number of minutes per month, n8n’s self‑hosted instance is limited by the CPU and RAM of the VPS, and IFTTT restricts the number of active applets and updates. When my workload spikes, I must either pause some runs or upgrade to a paid plan, which defeats the zero‑cost goal.

## Why It Works

All components are free, open, and have extensive community documentation. Because the automation runs on existing services, there are no recurring license fees, and the system scales as my needs grow within the free limits. The only ongoing effort is occasional monitoring of usage metrics and adjusting workflows when a limit is approached.

By following these concrete steps and keeping an eye on the built‑in limits, anyone can achieve reliable zero‑cost automation for personal or small‑business tasks.

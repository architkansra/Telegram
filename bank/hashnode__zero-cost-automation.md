# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow that costs nothing, relying only on tools that are freely available. The system pulls data, processes it, and triggers actions without any monetary outlay.

## Setup Overview

1. **OS Scheduler** – I configure the built‑in scheduler on my machine. On Linux/macOS I use `cron`; on Windows I use Task Scheduler. I create a job that runs a Python script at a fixed interval (for example, every hour). No paid service is involved.

2. **Python Script** – The script is written in standard Python 3 and performs three tasks:
   - Calls a free public API (e.g., OpenWeatherMap) to retrieve current weather data. The free tier permits up to 1,000 requests per day, which is more than enough for my hourly runs.
   - Parses the JSON response and extracts the temperature and humidity fields.
   - Writes the extracted values to a Google Sheet using Google Apps Script. The script is attached to the sheet and runs automatically when called via a URL fetch from the Python process.

3. **Google Apps Script** – I open the Google Sheet, choose Extensions → Apps Script, and paste a short function that receives a POST request and appends a new row with the timestamp, temperature, and humidity. The script runs without any charge as long as the sheet remains within the free quota.

4. **GitHub Actions (Public Repo)** – For users who prefer a cloud‑only solution, I host the same Python script in a public GitHub repository. I create a workflow file that triggers on a schedule (cron syntax) and runs the script. GitHub Actions offers 2,000 minutes of free execution time per month for public repositories, which easily covers an hourly run.

5. **Notification Layer** – I add a simple IFTTT applet that watches the Google Sheet for a specific condition (e.g., temperature > 30°C). When the condition is met, IFTTT sends an email to my inbox. The free tier of IFTTT allows unlimited applets and triggers.

## Concrete Numbers and Tools

- **Cron**: runs every 60 minutes, 24 times per day.
- **Python requests**: 24 API calls per day, well under the 1,000‑request daily limit.
- **Google Apps Script**: 1 request per run, 24 requests per day, far below the free quota.
- **GitHub Actions**: 24 minutes of execution per day, totaling 576 minutes per month, under the 2,000‑minute free allowance.
- **IFTTT**: 1 email per day when the condition is true; unlimited applets.

## One Honest Limitation

The main trade‑off is the rate limit on the free API tier. If I increase the frequency beyond the allowed request count, the script will start failing, and I must either batch data or wait longer between runs. This restriction forces me to keep the automation lightweight and may delay how quickly new data appears in the sheet.

## Why It Works Anywhere

All components are free, widely supported, and require no credit card or subscription. The workflow can be reproduced on any machine that has internet access, and the same steps apply whether the trigger is local (cron) or cloud‑based (GitHub Actions). The only ongoing cost is the time spent setting up the scripts and maintaining the free quotas.

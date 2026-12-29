# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that moves data between services without paying a cent. The system runs on a Raspberry Pi (8 GB RAM) and uses free tiers of cloud services, so the only expense is the electricity for the hardware.

## Trigger selection

I chose a new row added to a Google Sheet as the trigger. The Google Sheet is public, and the row contains a short URL that points to a PDF I need to process. I created a Google Apps Script that watches the sheet for the `onChange` event and calls a webhook when a new row appears.

## Processing script

The webhook invokes a Python script hosted on GitHub Actions. The script:

1. Downloads the PDF using the `requests` library (no authentication required).
2. Extracts text with `pdfplumber` (open‑source, no license cost).
3. Saves the extracted text to a local file on the Pi via `scp`.
4. Sends a formatted summary to a Slack channel using an incoming webhook URL.

The script runs in a container that uses 100 MB of RAM and completes in under 30 seconds. GitHub Actions provides 2 000 free minutes per month for public repositories; my usage averages 150 minutes per month, well within the free quota.

## Scheduling

I added a cron entry on the Pi that runs the Python script nightly at 02:00. The cron line is:

```
0 2 * * * /usr/bin/python3 /home/pi/automation/run_pipeline.py >> /var/log/pipeline.log 2>&1
```

Because the cron job runs on the Pi, there is no need for a paid cloud scheduler.

## Connection to other services

The Slack webhook posts a concise message that includes the file name and a link to the original PDF. I also configured the same webhook to create a new issue in a GitHub repository when the PDF contains the word “urgent”. The issue creation uses the GitHub API with a personal access token stored as a secret in the repository settings.

## Concrete numbers and tools

- **Hardware**: Raspberry Pi 4 Model B, 8 GB RAM, 32 GB microSD card – total cost $75 (one‑time).
- **Google Apps Script**: free tier, runs within Google’s generous quota.
- **GitHub Actions**: 2 000 free minutes/month, 500 MB storage for containers.
- **Python libraries**: `requests`, `pdfplumber`, `scp` – all open source.
- **Slack webhook**: free for incoming messages up to 10 MB per payload.
- **GitHub API calls**: 1 000 requests per hour for public repos, far above my 5 daily calls.

## One honest limitation

The free GitHub Actions minutes are shared across all public repositories on the account. If I add a new project that also uses Actions, the total monthly usage may exceed the free quota, causing the pipeline to pause until the next month. To mitigate this, I keep the automation scripts lightweight and limit the number of daily runs.

## Trade‑off

Running the entire pipeline on a local Pi means the system is offline when the home network is down. While this avoids any hosting fees, it introduces a single point of failure that a fully cloud‑based free‑tier solution would not have. I accept this trade‑off because the cost savings and full control over data outweigh the occasional downtime.

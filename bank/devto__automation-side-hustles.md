# Automation side hustles

# Automation Side Hustles

I built my first side hustle by turning a repetitive manual task into a reliable automated workflow. The project started when I noticed that I spent several hours each week copying data from a public CSV file into a Google Sheet for a small e‑commerce niche. I wanted to free up that time to focus on client outreach and content creation.

## Step 1 – Identify a repeatable process
I listed every manual step I performed daily:
1. Download the CSV from the supplier’s site.
2. Open the file in Excel.
3. Copy the relevant rows.
4. Paste them into a Google Sheet that feeds a dashboard for my clients.

The entire sequence took about 45 minutes and required no specialized skill beyond basic spreadsheet handling.

## Step 2 – Choose a tool
I evaluated three options:
- **Zapier** (free tier limited to 100 tasks per month, $20 per month for the Starter plan)
- **Make.com** (free tier up to 1,000 operations, $9 per month for the Core plan)
- **Python script** on a cheap cloud VM (DigitalOcean droplet $5 per month, includes SSH access and a pre‑installed Ubuntu image)

For this project I chose the Python route because it gave me full control over the data transformation and eliminated the per‑task cost constraints of Zapier and Make.

## Step 3 – Set up the environment
I created a DigitalOcean droplet with 1 GB RAM, 1 CPU, and Ubuntu 22.04 LTS. On the server I installed:
- Python 3.11
- `pip install requests pandas gspread oauth2client`
- A service account JSON key from Google Cloud for API access to the Google Sheet.

I wrote a script named `sync_csv.py` that:
1. Uses the `requests` library to download the CSV from the supplier’s URL.
2. Parses the CSV with `pandas`, filtering rows that match the client’s product category.
3. Authenticates to Google Sheets via `gspread` and appends the new rows to a specific tab.
4. Logs success or failure to a local file for later review.

The script runs in under 2 minutes and can be scheduled with a simple `cron` entry that executes at 02:00 UTC every day.

## Step 4 – Package the service
I offered the automation as a monthly retainer to three existing clients who needed the same data pipeline. My pricing model was:
- **Setup fee:** $150 (covers server provisioning, script writing, and initial testing)
- **Monthly retainer:** $200 (includes monitoring, minor updates, and 2 hours of support)

Clients appreciated the transparency; the setup fee covered the one‑time cost of the droplet and my time, while the retainer ensured the script stayed functional.

## Step 5 – Market the side hustle
I promoted the service through two channels:
1. A dedicated post on a niche Discord server where several small business owners hang out. I explained the problem, showed a short demo video (screen‑recorded, 3 minutes), and linked to a simple landing page built with Carrd.
2. A LinkedIn article that described the workflow in detail, emphasizing the time saved (approximately 4 hours per week) and the low ongoing cost.

Both channels generated inbound inquiries, and within the first three weeks I secured three retainers, bringing in $600 of recurring revenue.

## Honest limitation
The main trade‑off is maintenance. The supplier occasionally changes the CSV format or the URL, which breaks the script. Each change requires a quick edit and a redeploy, typically taking 15–30 minutes. While this is manage

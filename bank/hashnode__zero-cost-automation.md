# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I have built a reliable workflow using only free tools and the existing hardware in my home office. The system runs continuously, handling repetitive tasks without any subscription fees.

## Core Components

- **Python 3.11** – I write small scripts that read, transform, and write data. The interpreter is installed locally, so there is no hosting cost.
- **cron (Linux) / Task Scheduler (Windows)** – I schedule the scripts to run at regular intervals. The scheduler is built into the operating system and requires no external service.
- **Google Sheets** – I store intermediate data in a shared spreadsheet. The spreadsheet’s built‑in functions let me perform calculations without writing additional code.
- **IFTTT (free tier)** – I create applets that move data between services (e.g., from Gmail to a Google Sheet) using the free tier, which allows up to three active applets.
- **GitHub Actions (free minutes)** – For tasks that need to run in the cloud, I use GitHub Actions. The free tier provides 2,000 minutes per month, which is sufficient for light workloads.

## Step‑by‑Step Implementation

1. **Identify the repetitive task** – I needed to extract email attachments, convert them to PDFs, and file them in a folder.
2. **Write a Python script** – The script uses the `email` library to download attachments, `PIL` to convert images to PDF, and `shutil` to move the files. It processes 250 files per run.
3. **Test the script locally** – I run it manually and verify that the output matches expectations. The script logs each step to the console, so I can see any errors immediately.
4. **Schedule the script** – I add a cron entry: `*/15 * * * * /usr/bin/python3 /home/user/automation/process_attachments.py`. This runs the script every fifteen minutes, ensuring near‑real‑time handling.
5. **Create an IFTTT applet** – The applet triggers on a new email with an attachment, then calls a webhook that invokes the Python script via a simple HTTP request. This eliminates the need for a constantly running client.
6. **Log results in Google Sheets** – At the end of each run, the script appends a row to a Google Sheet with the timestamp, number of files processed, and any error messages. I can view the sheet from any device.
7. **Monitor via GitHub Actions** – For occasional heavy batches, I set up a GitHub Action that runs the script on a shared runner. The action completes within the free minute quota and writes the same log row to the sheet.

## Concrete Numbers

- The Python script processes **250 files** per execution.
- Cron runs the script **96 times per day** (every 15 minutes).
- Total daily processing volume is **24,000 files**.
- IFTTT applet usage stays well below the free tier limit of **3 applets**.
- GitHub Actions consumes **≈300 minutes** per month, staying within the free allowance.

## Honest Limitation

The primary trade‑off is **reliance on my local machine being powered on**. If the computer is shut down or loses power, the cron job cannot execute, and the IFTTT webhook will fail until the machine restarts. This means the automation is not fully autonomous; it requires the hardware to be available. To mitigate this, I keep the machine in low‑power mode and use an inexpensive UPS, but the cost and effort of maintaining constant uptime are the only real drawbacks of a zero‑cost setup.

By using only freely available tools and scheduling them with built‑in

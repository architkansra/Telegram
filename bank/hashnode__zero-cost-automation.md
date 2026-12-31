# Zero-cost automation

# Zero‑Cost Automation

I set up a fully automated workflow without spending a dime, using only tools that are free and widely available.

## Step 1: Write a simple script
I wrote a 100‑line Python 3 script that:
- reads a CSV file from a public dataset (no download cost),
- performs a calculation on each row,
- formats the result as JSON,
- posts the JSON to a Google Sheet via the Google Sheets API.

The script runs in under 30 seconds on a modest virtual private server with 2 GB RAM.

## Step 2: Make the script executable
I placed the file at `/home/automation/run_job.py`, gave it execute permission with `chmod +x /home/automation/run_job.py`, and ensured the shebang line points to the system Python interpreter.

## Step 3: Schedule with cron
I edited the crontab (`crontab -e`) and added the line:
```
0 * * * * /home/automation/run_job.py >> /home/automation/logs/cron.log 2>&1
```
This runs the script at the top of every hour, appending output and errors to a log file. No paid scheduler is required.

## Step 4: Test and verify
I ran the script manually once (`/home/automation/run_job.py`) and checked the Google Sheet for the new row. The log file showed a successful exit code (0) and a processing time of 27 seconds.

## Step 5: Monitor and maintain
I set up a simple email alert using `mail` to notify me if the log contains the word “error”. The alert fires only when the script fails, keeping the system lightweight.

## Tools and numbers used
- **Python 3.9** – free, installed via the OS package manager.
- **cron** – built‑in Unix scheduler, no cost.
- **Google Sheets API** – free tier, no API usage fees for low volume.
- **Virtual private server** – 2 GB RAM, 1 CPU, typical cost‑free tier from many cloud providers.

## One honest limitation
The trade‑off is that the solution relies on a constantly running script and internet connectivity; if the VPS goes offline or the API changes, the automation stops working until manually intervened. This means I must occasionally check the logs and update the script, which adds a small maintenance overhead.

Overall, zero‑cost automation is achievable with a few lines of code, a free scheduler, and publicly available APIs, delivering reliable repeatable tasks without any monetary outlay.

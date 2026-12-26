# Zero-cost automation

# Zero‑Cost Automation

I have built a system that runs completely free, using only tools that require no subscription. It handles repetitive tasks for my personal and side projects, and it can be set up in under an hour.

## Step 1: Choose a free scripting environment  
I write a Python script that pulls data from a public API and writes to a CSV file stored in Google Drive. The script runs on my laptop and is triggered by a simple cron job on a free‑tier cloud instance (the free tier of Oracle Cloud always‑free provides a VM with 1 GB RAM and 1 CPU).

## Step 2: Set up a schedule  
In the VM’s crontab I add a line that runs the script at 02:00 UTC every day. The cron entry looks like this:

```
0 2 * * * /usr/bin/python3 /home/pi/automation/fetch_data.py >> /home/pi/automation/log.txt 2>&1
```

This ensures the script runs automatically without any manual intervention.

## Step 3: Store results in a free cloud service  
The CSV file is saved to a Google Drive folder using the Google Drive API. I use the `pydrive` library, which authenticates with a single OAuth token that I generate once and store securely on the VM.

## Step 4: Monitor execution  
I enable email alerts from the VM’s monitoring service (the free tier sends a notification if the script fails to start). The log file contains the execution time and any error messages, which I review weekly.

## Concrete numbers and tools  
- **Python version:** 3.9  
- **Library:** `pydrive` (v1.5.0)  
- **VM:** Oracle Cloud Free Tier (1 GB RAM, 1 CPU)  
- **Cron frequency:** once per day  
- **Runtime per run:** ~30 seconds  
- **Data size:** ~200 KB per run  

## One honest limitation  
The free VM goes to sleep after a period of inactivity, which means the cron job may miss its window if the VM is not awake at 02:00 UTC. To mitigate this, I set a small “wake‑on‑LAN” script that powers the VM on at 01:55 UTC, but this adds a modest electricity cost and requires the VM to have a public IP address.

Overall, this zero‑cost automation pipeline delivers consistent results with minimal overhead, and it can be replicated with any free scripting language and scheduling tool.

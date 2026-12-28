# Zero-cost automation

# Zero‑Cost Automation  

I’ve built a reliable workflow that runs without any subscription fees, using only free tools and a few lines of code. The system pulls data from a public API, transforms it, and writes the result to a local file that I can access from any device. Below is the exact setup I use, step by step, with concrete numbers and tools.

## The script  

I wrote a 27‑line Python script (Python 3.11) that:  

1. Imports `requests` and `csv`.  
2. Calls the endpoint `https://api.publicdata.io/v1/records` with the query parameter `format=json`.  
3. Parses the JSON response, extracts the fields `id`, `title`, and `value`.  
4. Appends each record as a new row in `data_log.csv`.  

The script runs on any machine that has Python installed; no external services are required beyond the API itself.

## Automation trigger  

I configure the operating system to invoke the script automatically. On my Linux box I add a line to the crontab file:  

```
*/30 * * * * /usr/bin/python3 /home/user/automation/pull_data.py >> /home/user/automation/cron.log 2>&1
```  

On Windows I create a basic task that runs `python.exe` with the script path as an argument. The task is set to start at system boot and repeat every 30 minutes. This eliminates any manual step.

## Storage and access  

The CSV file lives in a folder that syncs to a free cloud storage service (e.g., Google Drive’s free tier). Because the file is plain text, I can open it in any spreadsheet program or view it directly from a mobile device. The sync occurs in the background, so the latest data is always available without extra cost.

## One honest limitation  

The free tier of the cloud sync service imposes a daily bandwidth cap of 15 GB. If the API returns large payloads, I must limit the number of records per run or accept a short delay while the file uploads. This trade‑off means I occasionally throttle the request parameters to stay within the limit.

## Why it works  

All components are freely available: Python, the `requests` library (installed via `pip install requests`), the CSV module (built‑in), and the cloud storage client that offers a generous free quota. No paid SaaS, no trial periods, and no recurring fees. The workflow can be reproduced on any computer, and the same script continues to run indefinitely as long as the API remains reachable.

Feel free to adapt the script to your own data source, adjust the field mapping, or change the storage destination. The core idea — write a small, self‑contained script and let the OS handle the timing — remains the same, and it costs nothing but a few minutes of setup.

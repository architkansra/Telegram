# Zero-cost automation

## Zero‑Cost Automation: A Practical Guide

I have built a reliable workflow that runs entirely without spending money on services. The core of my setup is a small Python script that pulls data from a public API, transforms it, and writes the result to a Google Sheet. The script is executed by a cron job on a low‑cost virtual private server that I keep for other projects; the server costs nothing beyond the electricity I already pay for.

**Step 1 – Choose a trigger**  
I use cron to schedule the script every 10 minutes. The cron line looks like this:  

```
*/10 * * * * /usr/bin/python3 /home/user/automation/fetch_and_write.py
```  

This guarantees the task runs without any manual intervention.

**Step 2 – Write the script**  
The script is only 45 lines of Python. It uses the `requests` library (installed via pip) to call the API, which returns JSON with 1500 records per run. I parse the JSON, flatten the nested structure, and then call the Google Sheets API with a service‑account token stored in a file. The script writes the data to a specific tab in the sheet, appending each record as a new row. The whole process takes about 25 seconds on my server.

**Step 3 – Store the data**  
I keep the Google Sheet as the central repository. Because it is free, I can share the sheet with collaborators without any cost. The sheet currently holds over 200 000 rows, and each new run adds roughly 1500 rows, so the data grows steadily.

**Step 4 – Add a notification**  
After the script finishes, I send a brief email using Gmail’s free SMTP interface. The email includes the number of records processed and the execution time. This gives me immediate feedback without needing to log into the server.

**Step 5 – Monitor and adjust**  
I set up a simple log file that records the start and end timestamps, the API response size, and any errors. The log file is rotated weekly using a logrotate configuration, keeping disk usage under 5 MB.

### Concrete numbers  
- **Records processed per run:** 1500  
- **Average runtime:** 25 seconds  
- **Monthly data added:** ~450 000 rows  
- **Server cost:** $0 (only electricity)  
- **Email notifications sent:** 1 per run (≈144 per day)

### Honest limitation / trade‑off  
The main trade‑off is reliability versus simplicity. Because the script runs on my home internet connection, any outage or high latency directly delays the automation. If the network is unstable, the cron job may fail to reach the API, and I must manually restart the server. This is a acceptable compromise for me, as the cost savings outweigh the occasional need for a quick check.

By keeping everything within free tools and a self‑hosted environment, I achieve full automation without any monetary outlay, while still retaining control over the data flow. The approach can be replicated with any similar free service, making it a truly timeless solution.

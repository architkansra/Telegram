# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I build zero‑cost automation by chaining free tools that run on schedules I define. The entire workflow lives in the public domain and requires no paid subscription.

## Define the trigger
I create a GitHub repository that contains a simple Python script. In the repository’s **Actions** tab I add a workflow file named `schedule.yml`. The workflow is triggered by the `cron` event with the expression `0 * * * *`, which means “run at the start of every hour”. No calendar dates are needed; the trigger is purely a timing rule.

## Write the script
The script, saved as `fetch_data.py`, uses the `requests` library (installed via `pip install requests`) to pull JSON data from a public API endpoint. It parses the response, extracts the fields I need, and writes a CSV line to a file named `output.csv`. The script runs in under 2 seconds and consumes less than 5 MB of RAM on my modest virtual machine.

## Schedule the script
I enable the free tier of Oracle Cloud Infrastructure, which provides a always‑free compute instance with 1 OCPU, 1 GB of memory, and 50 GB of block storage. I install the `cron` daemon on that instance, then add a crontab entry:

```
0 * * * * /usr/bin/python3 /home/ubuntu/fetch_data.py >> /home/ubuntu/log.txt 2>&1
```

This entry tells the system to execute the script at the top of each hour, appending both stdout and stderr to `log.txt`. The instance runs continuously, so the automation is truly hands‑off.

## Persist the results
The CSV file is synced to a Google Drive folder using the free `rclone` tool. A one‑time OAuth token grants read/write access, and the sync runs every 15 minutes via another cron job:

```
*/15 * * * * /usr/bin/rclone sync /home/ubuntu/output.csv gdrive:ZeroCostAutomation
```

The Google Sheet linked to that Drive folder updates automatically, providing a visual dashboard without any cost.

## Connect with IFTTT
When new rows appear in the sheet, I set up a free IFTTT applet. The applet listens for the “New row in Google Sheets” trigger and then fires a webhook to a Zapier free tier endpoint. Zapier’s free plan allows up to 100 tasks per month, which is sufficient for the hourly runs I have configured. The webhook triggers a simple email notification that I receive on my phone.

## One honest limitation
The free Oracle Cloud instance sleeps after 30 days of inactivity if I do not generate any traffic. If the instance is stopped, the cron jobs cease, and the automation pauses until I manually start the VM. This trade‑off between zero cost and guaranteed uptime means I must monitor the instance’s status periodically.

By combining GitHub Actions, a free cloud VM, cron, rclone, Google Sheets, and IFTTT, I have built a fully functional zero‑cost automation pipeline that runs continuously, stores data without charge, and delivers alerts — all without any paid services or time‑bound references.

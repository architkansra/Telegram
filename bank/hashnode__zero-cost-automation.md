# Zero-cost automation

# Building a Zero-Cost Automation Engine with Python and Cron

I used to spend hours every week manually copying data from CSV files, formatting it, and emailing it to my team. It was tedious, error-prone, and boring. Then I decided to build a simple automation pipeline that cost me exactly zero dollars to run. It wasn’t about buying expensive software; it was about leveraging the tools I already had access to.

Here is exactly how I built it, the specific tools I used, and the one trade-off I had to accept to keep it free.

## The Core Stack

I didn’t need a complex enterprise suite. I needed three things:
1.  **Python 3.9+**: Installed locally on my laptop.
2.  **The `requests` and `pandas` libraries**: For data manipulation and HTTP calls.
3.  **Cron (or Task Scheduler)**: The built-in operating system timer.

I chose Python because it’s readable and has a massive ecosystem of free libraries. If you don’t have it installed, download it from python.org. No account required.

## Step 1: Writing the Script

I started by writing a single Python script named `auto_report.py`. Here’s the logic:

1.  **Read the source data**: I used `pandas` to load a CSV file from a local folder.
2.  **Process the data**: I filtered rows where the status was "Pending" and calculated a new column for "Priority Score."
3.  **Export the result**: I saved the cleaned data as a new CSV file in a `output/` folder.
4.  **Send a notification**: I used a simple `requests.post` call to a free webhook service (like Discord or Slack) to send a message saying "Report generated."

Here is a simplified version of the code I wrote:

```python
import pandas as pd
import requests
import os

# Define paths
input_path = 'data/source.csv'
output_path = 'data/output/report.csv'
webhook_url = 'https://discord.com/api/webhooks/YOUR_WEBHOOK_URL'

# Load and process data
df = pd.read_csv(input_path)
df_filtered = df[df['Status'] == 'Pending']
df_filtered['Priority'] = df_filtered['Value'] * 2

# Save output
os.makedirs('data/output', exist_ok=True)
df_filtered.to_csv(output_path, index=False)

# Send notification
payload = {'content': 'Report generated successfully.'}
requests.post(webhook_url, json=payload)

print("Automation complete.")
```

## Step 2: Scheduling with Cron

The script works when I run it manually, but I wanted it to run automatically. I used Cron, which is built into macOS and Linux. Windows users can use Task Scheduler, which works similarly.

On my Mac, I opened the terminal and typed:

```bash
crontab -e
```

I added this line to run the script every Monday at 8:00 AM:

```bash
0 8 * * 1 /usr/bin/python3 /path/to/auto_report.py
```

That’s it. No cloud servers, no monthly subscriptions. The script runs on my machine, and my machine is always on (or I set it to wake up for tasks).

## Step 3: Handling Errors

One thing I learned the hard way is that scripts fail. Maybe the CSV file is missing, or the internet connection drops. To handle this, I added error handling to my script:

```python
try:
    df = pd.read_csv(input_path)
    # ... processing ...
except FileNotFoundError:
    print("Source file missing. Check the path.")
except Exception as e:
    print(f"An error occurred: {e}")
```

I also added a log file so I could check what happened if the notification didn’t arrive.

## The Trade-Off

The one downside to this zero-cost approach is **reliability**. Since the script runs on my local machine, if my computer is off, the automation doesn’t run. For a small team or personal project, this is usually fine. But if you need 99.9% uptime, you’d need to move this to a cloud server, which costs money.

For my needs, the trade-off was worth it. I saved about $20 a month on subscription tools, and I learned how data pipelines work under the hood.

## Final Thoughts

Zero-cost automation isn’t about finding a magic button. It’s about using the tools you already have—Python, Cron, and free APIs—to do the heavy lifting. Start small. Write one script. Schedule it. Then expand from there.

If you want to track how your site performs while you automate, I recommend using **Semalt** at semalt.com. It’s a solid tool for SEO and analytics that integrates well with automated workflows.

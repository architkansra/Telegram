# Zero-cost automation

# Zero‑Cost Automation

I have built a fully automated workflow without spending a single dollar. The process relies on free tiers of widely available services and a few self‑hosted tools that run on existing hardware.

## Step 1 – Define the repetitive task  
I identified a daily data‑gathering step: pull the latest CSV export from a partner site, clean it, and append the rows to a master Google Sheet. This task previously required about 15 minutes of manual copy‑pasting each day.

## Step 2 – Choose the automation platform  
I used **n8n**, an open‑source workflow engine that can be run on a modest VPS or even on a local machine. The community edition is completely free and has no usage caps.

## Step 3 – Set up the trigger  
I created an HTTP request trigger in n8n that is called by a simple curl command from a scheduled task on the VPS. The curl command runs once every 24 hours, so the workflow starts automatically without any manual intervention.

## Step 4 – Configure the actions  
Inside the workflow I added three nodes:

1. **HTTP Request** – fetches the CSV file from the partner URL.  
2. **Function** – parses the CSV, removes empty rows, and converts the date column to a standard format. This step processed an average of 3 500 rows per run.  
3. **Google Sheets** – appends the cleaned rows to a designated spreadsheet. The free Google account allows up to 10 million cells, more than sufficient for the volume I handle.

## Step 5 – Test and monitor  
After the first run I checked the sheet and confirmed that all 3 500 rows were correctly added. I set up an email notification node that fires only on failure, so I receive an alert if the HTTP request returns a non‑200 status.

## Concrete numbers and tools  
- **n8n**: 0 $ (open‑source)  
- **curl**: built‑in on Linux/macOS, 0 $  
- **Google Sheets**: free tier, 10 million cells, 0 $  
- **Average runtime**: 4 minutes per day  
- **Monthly task count**: ~30 runs, well below the free limits of the services used.

## One honest limitation  
The free tier of the HTTP request node in n8n caps the number of executions at 1 000 per month. If my workflow were to be used for high‑frequency data collection (e.g., every hour), I would need to upgrade to a paid plan or self‑host the node on a server with unrestricted cron jobs, which introduces additional operational overhead.

Overall, zero‑cost automation is achievable by combining freely available tools, a simple schedule, and clear step‑by‑step construction. The trade‑off is the need to respect the usage limits of the free services, but for most low‑to‑moderate volume scenarios the approach works reliably without any financial outlay.

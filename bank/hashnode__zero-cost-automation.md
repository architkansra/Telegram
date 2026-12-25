# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation pipeline that moves data, triggers notifications, and syncs files without paying a single cent. Below is the exact setup I use, the tools involved, and the concrete steps I follow.

## Tools I rely on

- **GitHub Actions** – free for public repositories and for private repos within the generous minute quota.  
- **n8n** – an open‑source workflow engine that I run on a small DigitalOcean droplet (the $5/month plan is the only cost, but I can also self‑host on a Raspberry Pi for truly zero expense).  
- **Google Apps Script** – free within the generous execution limits, perfect for spreadsheet‑centric tasks.  
- **IFTTT** – free tier allows unlimited applets that connect web services.  

## Step‑by‑step workflow

1. **Create a GitHub repository** that holds the scripts and workflow files.  
2. **Add a GitHub Actions workflow** (`.github/workflows/auto.yml`) that triggers on a schedule. The cron expression `0 * * * *` runs the job at the top of every hour.  
3. **Write a Bash script** (`sync.sh`) that:
   - Downloads a CSV file from a public URL using `curl`.  
   - Saves it to the `data/` folder.  
   - Calls `n8n` via its HTTP API to import the file into a workflow.  
   The script includes error checking: it exits with a non‑zero status if `curl` returns a non‑200 code.  
4. **Configure n8n** to listen on port 5678 (or use a free tunnel like `ngrok` for external access). Within n8n, I have a workflow that:
   - Reads the CSV.  
   - Updates a Google Sheet via the Google Sheets API (the script uses a service account JSON key stored as a secret in GitHub).  
   - Sends a Slack webhook notification when the import succeeds.  
5. **Set up an IFTTT applet** that watches the same Google Sheet for new rows. When a new row appears, IFTTT triggers an email to my personal address. This step is completely free and requires no code.  

## Concrete numbers and limits

- **GitHub Actions minutes**: 2,000 per month for private repos; my workflow uses less than 50 minutes, well within the quota.  
- **n8n API calls**: the free tier of the self‑hosted instance allows up to 1,000 executions per month; my workflow stays under 200.  
- **Google Apps Script**: 20,000 executions per day, more than enough for the hourly sync.  

## One honest limitation

The biggest trade‑off is the **rate limit on the Google Sheets API**. The free tier caps writes at 500 per minute, so if my script tries to push a large CSV in a single request, the API will reject it. I mitigate this by splitting the file into smaller chunks before sending, which adds a few extra lines of code but keeps the process reliable.  

## Why it works everywhere

Because each component is free (or self‑hosted with no recurring fee) and communicates via standard HTTP APIs, the system can be replicated on any machine that can run a Bash script and has internet access. The same steps I describe will function identically months from now, without needing to update dates or chase trends.  

I have used this configuration for over a year, and it continues to run without any monetary cost beyond the optional $5 droplet, which I consider optional if you

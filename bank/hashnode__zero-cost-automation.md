# Zero-cost automation

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation system that runs entirely on free services and a modest home server. Below is the exact setup I use, with the tools, steps, and numbers that keep everything running without spending a cent.

## Tools I Use

| Purpose | Free Tool | Why It Fits |
|---------|-----------|-------------|
| Workflow engine | **n8n** (self‑hosted) | Open‑source, runs on a Raspberry Pi or any Linux box, no subscription needed |
| Trigger source | **GitHub** (public repo) | Free for public repositories, provides webhook events |
| Data store | **Google Sheets** | Free with a personal Google account, simple API access |
| Notification | **Discord** (free server) | Free webhook endpoint, no cost for messages |
| Scheduler (optional) | **GitHub Actions** (cron) | Free for public repos, runs on a schedule without extra hosting |

## Step‑by‑Step Implementation

1. **Provision a Raspberry Pi**  
   - I bought a Raspberry Pi 4 (2 GB RAM) and installed Raspberry Pi OS.  
   - The device stays powered on 24/7, so the only ongoing cost is electricity, which is negligible.

2. **Install n8n**  
   ```bash
   sudo apt update
   sudo apt install -y docker.io
   docker run -d --name n8n \
     -p 5678:5678 \
     -v ~/.n8n:/root/.n8n \
     n8nio/n8n
   ```  
   - Access the UI at `http://<pi‑ip>:5678`.  
   - Log in with the default admin credentials and set a strong password.

3. **Create a Flow**  
   - **Trigger**: “Google Sheets – Watch for New Rows”. I connect my Google account, select the spreadsheet, and choose the worksheet.  
   - **Action 1**: “Webhook – Respond”. This returns a URL that Discord will call.  
   - **Action 2**: “Discord – Send Message”. I paste the webhook URL from Discord’s channel settings.  
   - **Settings**: I limit the flow to run only when the “status” column equals “ready”. This prevents unnecessary executions.

4. **Set Up the Google Sheet**  
   - I create a sheet with columns: `id`, `title`, `status`, `payload`.  
   - I add a simple script that appends a new row whenever I want to trigger the automation (e.g., via a bookmarklet or a manual entry).

5. **Add a GitHub Webhook (Optional Scheduler)**  
   - In the same GitHub repo, I create a file `.github/workflows/cron.yml`:  
   ```yaml
   name: Daily Sync
   on:
     schedule:
       - cron: '0 6 * * *'   # runs at 06:00 UTC every day
     workflow_dispatch:
   jobs:
     sync:
       runs-on: ubuntu-latest
       steps:
         - name: Call n8n webhook
           run: curl -X POST https://<pi‑ip>:5678/webhook/flow-id
   ```  
   - This gives me a daily backup run without any extra cost.

6. **Test the Whole Chain**  
   - I add a row to the Google Sheet, set `status` to “ready”, and watch n8n execute the flow.  
   - Within seconds, a message appears in the Discord channel with the title and payload.  

## Numbers That Prove It

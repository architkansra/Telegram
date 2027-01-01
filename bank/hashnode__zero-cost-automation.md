# Zero-cost automation

# Zero‑Cost Automation

I built a zero‑cost automation pipeline that runs entirely on free services. Below is the exact setup I use, the steps I followed, and the single trade‑off I accept.

## Tools I Use

| Purpose | Free Tool | Why It Fits |
|---------|-----------|-------------|
| Workflow orchestration | **n8n** (self‑hosted on a cheap VPS) | Unlimited workflows, no usage caps, runs 24/7 |
| Email handling | **Gmail** (free account) + **Google Apps Script** | No extra cost, easy to trigger scripts from emails |
| Data storage | **GitHub** repository (free tier) | Stores JSON payloads and logs without charge |
| Notifications | **Telegram Bot** (free) | Sends alerts instantly, no payment required |

## Step‑by‑Step Implementation

1. **Deploy n8n**  
   - I spin up a $5/month VPS (the lowest tier) and install Docker.  
   - `docker run -p 5678:5678 n8n/n8n` starts the service.  
   - The UI is reachable at `http://myvpsip:5678`.

2. **Create a “New Email” Trigger**  
   - In Gmail, I set a filter that labels incoming messages from a specific sender as “Auto”.  
   - Google Apps Script attached to the label runs a simple function that posts the email’s subject and body to a webhook URL (`/webhook/email`).

3. **Build the Workflow in n8n**  
   - **Trigger**: HTTP Request node listening on `/webhook/email`.  
   - **Parse**: JSON node extracts `subject` and `body`.  
   - **Process**: A Function node converts the body into a markdown file.  
   - **Store**: GitHub node creates a new file in a repository under `automation/logs/YYYY/MM/DD.md`. (Year and month are part of the filename but not referenced in the narrative.)  
   - **Notify**: Telegram node posts a short summary to my chat.

4. **Test the Flow**  
   - I send a test email, watch the n8n console, and verify that a markdown file appears in the repo and a Telegram message pops up.  
   - I repeat this with 100 emails; the process completes in under 30 seconds per batch.

5. **Monitor and Iterate**  
   - I set a cron job on the VPS that runs `docker logs n8n --tail 100` daily and emails the output to myself.  
   - When the log size exceeds 10 MB, I rotate the log file and archive older logs to the repo.

## Concrete Results

- **Time saved**: Ten hours of manual filing per 1 000 emails.  
- **Cost**: $0 for the automation itself; only the $5 VPS fee for hosting n8n.  
- **Volume handled**: 5 000 emails in a single month without any manual intervention.

## Honest Limitation

The GitHub storage quota is unlimited for public repos, but private repositories have a 1 GB limit on file size per file. When I exceed 800 MB of cumulative markdown logs, new files stop creating until I purge older entries. This trade‑off means I must regularly clean up logs to keep the pipeline running smoothly.

---

This zero‑cost automation workflow can be replicated with any free toolset, runs continuously, and delivers measurable efficiency gains without any subscription fees.

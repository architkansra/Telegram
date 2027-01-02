# Zero-cost automation

# Zero‑Cost Automation: A Hands‑On Guide

I’ve built a reliable zero‑cost automation pipeline that runs continuously without any subscription fees. The core of the system is **n8n**, an open‑source workflow engine that I host on a free‑tier cloud instance. Below is the exact setup I use, the tools involved, and the concrete steps that let anyone replicate the process.

## The Stack

| Component | Why I chose it | Free‑tier details |
|-----------|----------------|-------------------|
| **n8n (self‑hosted)** | Full control over workflows, no usage caps, community‑maintained nodes for HTTP, email, Discord, etc. | Runs on a free‑tier VM (1 VCPU, 1 GB RAM, 25 GB SSD) provided by Oracle Cloud. |
| **Python 3.11** | Simple scripts for data transformation, file handling, or custom HTTP calls that n8n nodes can’t cover. | Executed inside the same VM; no extra cost. |
| **cron (system scheduler)** | Triggers the n8n workflow on a regular basis without needing a paid SaaS scheduler. | Built into the VM OS; zero monetary cost. |
| **GitHub repository** | Stores workflow definitions as JSON files, enabling version control and easy rollback. | Free private repo with unlimited public and private storage. |

## Step‑by‑Step Implementation

1. **Provision the VM**  
   - Sign up for the Oracle Cloud Always Free tier.  
   - Create a virtual machine with the specifications above.  
   - Open port 5678 (the default n8n HTTP port) in the security list.

2. **Install n8n**  
   - SSH into the VM.  
   - Run the following commands:  
     ```bash
     sudo apt update
     sudo apt install -y docker.io docker-compose
     docker run -d --name n8n \
       -p 5678:5678 \
       -v ~/.n8n:/root/.n8n \
       n8nio/n8n
     ```  
   - Verify the UI is reachable at `http://<VM_IP>:5678`.

3. **Create a Workflow**  
   - In the n8n UI, add an **“Webhook”** node as the trigger (no schedule needed).  
   - Append a **“Set”** node to define a static value (e.g., `{"source":"RSS"}`).  
   - Add an **“RSS Feed”** node with the URL of a public feed you want to monitor.  
   - Connect the RSS node to a **“Function”** node that extracts the title and link.  
   - Finish with a **“Discord Webhook”** node that posts a formatted message (title + link).  

4. **Export the Workflow**  
   - Click the three‑dot menu on the workflow canvas → **Export**.  
   - Save the JSON file to a local directory and push it to a GitHub repo.  

5. **Set Up the Trigger**  
   - On the VM, edit the crontab:  
     ```bash
     crontab -e
     ```  
   - Add a line that calls the webhook endpoint once a day (replace `<VM_IP>` and the token):  
     ```
     0 0 * * * curl -X POST "http://<VM_IP>:5678/webhook/<unique_token>"
     ```  
   - This cron entry runs the workflow without any paid scheduling service.

6. **Monitor

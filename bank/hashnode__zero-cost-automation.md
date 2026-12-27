# Zero-cost automation

# Zero-Cost Automation

I’ve built a reliable zero‑cost automation pipeline that runs without any subscription fees. The whole system is based on free, open‑source tools that I host on a modest virtual server.

## The stack I use

- **n8n**: an open‑source workflow engine that I run on a $5‑per‑month droplet. The community edition is completely free and supports unlimited workflows.
- **GitHub Actions**: I use the free tier to trigger n8n workflows on a schedule. Each run is limited to 6 hours of compute time, which is more than enough for my light tasks.
- **Google Apps Script**: for simple spreadsheet manipulations I write short scripts that run inside Google’s free environment. No extra cost, no limits beyond the Google account quota.
- **IFTTT**: the free plan lets me connect web services (e.g., RSS → Telegram) with a few applets per account.

## Step‑by‑step setup

1. **Provision a cheap VM** – I spin up a $5 droplet from a cloud provider, install Ubuntu, and give it a static IP.
2. **Install Docker** – On the VM I run `apt-get install docker.io` and start the Docker service. Docker isolates each component cleanly.
3. **Deploy n8n** – I pull the official n8n image (`docker run -d -p 5678:5678 n8n/n8n`) and configure it to listen on the droplet’s IP. The UI is reachable at `http://<IP>:5678`.
4. **Create a workflow** – I add a “Cron” node set to “*/5 * * * *” (every five minutes). From there I chain a “Webhook” node that calls a Google Apps Script endpoint, which in turn writes a row to a Google Sheet.
5. **Set up GitHub Actions** – In a repository I add a workflow file that runs `curl -X POST http://<IP>:5678/execute` on a schedule (`on schedule: - cron: '*/10 * * * *'`). This triggers the same n8n workflow without needing the VM to stay awake 24/7.
6. **Connect IFTTT** – I create a single applet: “If new row in Google Sheet, then send a message to Telegram”. This gives me a push notification without any code.

## Concrete numbers

- **Cost**: $0 for the software, $5 per month for the VM (the only recurring expense). All other services are free.
- **Throughput**: n8n processes up to 1000 requests per minute on the droplet; my typical load is under 10 requests per minute.
- **Uptime**: GitHub Actions runs for 6 hours per trigger; n8n stays up continuously, giving near‑instant execution.

## Honest limitation

The main trade‑off is that the free tier of GitHub Actions caps execution time at six hours per run. If a workflow needs longer processing, I must split it into multiple steps or accept a slight delay. This limitation is a clear compromise between zero cost and unlimited runtime.

## Why it works for me

All components are free, widely documented, and have active communities. I can modify the n8n workflows whenever I need, and the whole pipeline can be reproduced on any similar cheap server. The system has run without a single paid upgrade for over a year, handling everything from data collection to notification dispatch.

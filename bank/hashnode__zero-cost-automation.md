# Zero-cost automation

# Zero-Cost Automation: A Free Stack That Runs Without a Subscription

I stopped paying for automation when I realized my monthly subscription bills were eating the savings I was trying to build. I rebuilt my recurring tasks on a stack that costs exactly zero dollars per month, requires no credit card, and runs on hardware I already control or on generous free tiers.

Here is the stack I use and the exact workflow I run.

## The tools

I rely on four layers, none of which charge me a recurring fee:

- **n8n** (self-hosted): A visual workflow tool I run inside Docker. It handles triggers, logic, and integrations without a cloud subscription.
- **Oracle Cloud Always Free**: An ARM-based virtual machine with 4 OCPUs and 24 GB of RAM. It hosts my n8n instance and a few cron jobs.
- **GitHub Actions**: 2,000 free minutes per month for public repositories. I use it for lightweight scripts that do not need a persistent server.
- **Google Apps Script**: Free with a Google account. I use it for simple spreadsheet triggers and email notifications.

Total monthly cost: **$0**.

## A concrete automation I run

I monitor a product page for a price drop and notify myself when it falls below $40.

### Step 1: Host the engine

I provisioned an Oracle Always Free instance, installed Docker, and launched n8n with a `docker-compose.yml` file:

```yaml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n
    restart: always
    ports:
      - "5678:5678"
    environment:
      - N8N_HOST=mydomain.com
      - N8N_PORT=5678
      - N8N_PROTOCOL=https
      - NODE_ENV=production
    volumes:
      - ./n8n-data:/home/node/.n8n
```

I pointed a free subdomain at the instance and set up SSL with Let's Encrypt via Certbot. The entire setup took about 90 minutes.

### Step 2: Build the workflow

Inside n8n, I created this workflow:

1. **Cron trigger** – Runs every 6 hours.
2. **HTTP Request** – Fetches the product page HTML.
3. **Code node** – Parses the price out of the HTML using a regular expression.
4. **IF node** – Checks if `price < 40`.
5. **True branch**:
   - **Telegram node** – Sends me a message with the product link and price.
   - **Google Sheets node** – Appends a row with timestamp, product, and price.
6. **False branch** – Does nothing and ends.

### Step 3: Keep it alive

I added a systemd service so n8n restarts automatically if the server reboots:

```ini
[Unit]
Description=n8n
After=docker.service
Requires=docker.service

[Service]
Restart=always
ExecStart=/usr/bin/docker compose -f /opt/n8n/docker-compose.yml up
ExecStop=/usr/bin/docker compose -f /opt/n8n/docker-compose.yml down

[Install]
WantedBy=multi-user.target
```

## What zero-cost actually means

Zero dollars does not mean zero effort. I spend roughly 15 minutes per month updating Docker images, renewing certificates, and checking execution logs. When a target website changes its HTML structure, my parser breaks and the workflow stops silently unless I remember to check it.

That is the honest trade-off: paid services usually include uptime monitoring, support, and automatic handling of API changes. With a zero-cost stack, I am the support team. If the instance goes down

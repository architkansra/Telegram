# Zero-cost automation

# Building a Zero-Cost Automation Workflow with n8n and GitHub Actions

I used to spend hours every week manually copying data from email attachments into spreadsheets, then emailing those spreadsheets to my team. It was tedious, error-prone, and boring. Today, I handle that entire process automatically, and I didn’t pay a dime for the infrastructure.

The secret isn’t a single magic tool; it’s stitching together free-tier services that talk to each other. My go-to stack for this is **n8n** (self-hosted) combined with **GitHub Actions** for lightweight triggers, and **Notion** or **Google Sheets** as the data destination. Here is exactly how I built it, the specific tools I used, and one trade-off you need to accept.

### The Setup: Self-Hosting n8n

Most people think "no-code automation" means paying for Zapier or Make. I switched to **n8n** because it is fair-code and can be self-hosted for free. I run it on a cheap VPS (like a $5/month DigitalOcean droplet) or even an old laptop that stays on 24/7. For a true zero-cost approach, you can run it locally on your machine, but self-hosting on a free tier of a cloud provider (like Oracle Cloud’s always-free tier) is more reliable.

Why n8n? Because it allows you to write custom JavaScript nodes if the pre-built ones don’t fit your needs. It’s flexible without being as complex as raw Python scripts.

### Step 1: The Trigger – GitHub Actions

I don’t need a heavy server watching my email 24/7. Instead, I use **GitHub Actions** as a lightweight trigger. Here’s the logic:

1.  I create a simple Python script that watches a specific folder or checks an API endpoint.
2.  I push this script to a private GitHub repository.
3.  I configure a GitHub Action to run this script every hour (or on a specific schedule using `cron`).
4.  When the script finds new data, it sends a webhook to my n8n instance.

This saves me from paying for a dedicated server just to "check" for new data. GitHub handles the scheduling for free.

### Step 2: The Logic – n8n Workflow

Once the webhook hits my n8n instance, the real work begins. I built a workflow with these nodes:

1.  **Webhook Node:** Receives the payload from GitHub.
2.  **HTTP Request Node:** Fetches the actual data from the source (e.g., an API or a file).
3.  **Code Node:** I write a small JavaScript snippet to clean the data. For example, removing extra spaces or formatting dates. This is where n8n shines—you can tweak the logic without redeploying code.
4.  **Google Sheets Node:** Appends the cleaned data to a specific row in my master spreadsheet.

### Step 3: The Output – Notion or Google Sheets

I chose **Google Sheets** for this example because it’s universally accessible. If you prefer **Notion**, the process is identical, just using the Notion API node in n8n. The data ends up in a structured table, ready for analysis.

### The Honest Trade-Off: Maintenance Over Headless Simplicity

Here’s the catch: **You are responsible for uptime.**

When you use Zapier, they handle server crashes, API changes, and updates. When you self-host n8n, you are the sysadmin. If your server goes down, your automation stops. You need to set up a simple health check (like a free UptimeRobot account) to ping your n8n instance every 5 minutes. If it’s down, you get an email.

It’s not "set and forget." It’s "set, monitor, and fix if needed." But for the price of a free VPS or even just your own computer, the control is worth it.

### Why This Beats Paid Tools

1.  **Unlimited Executions:** Zapier limits you to 100-1,000 tasks per month on free plans. n8n has no limit on self-hosted instances.
2.  **Custom Logic:** Need to parse a weird PDF? Write a custom code node. No need to wait for Zapier to add a new app.
3.  **Data Privacy:** Your data stays on your server. No third-party vendor scanning your payloads.

### How to Start Today

1.  Sign up for a free GitHub account.
2.  Create a repository and add a simple `main.py` script that prints "Hello" and pushes it.
3.  Set up a GitHub Action to trigger a webhook to `http://your-n8n-instance/webhook`.
4.  Install n8n on a free-tier VPS or locally.
5.  Build the workflow in n8n to receive that webhook and log to a Google Sheet.

It takes about an hour to set up the first time. After that, it runs silently in the background, saving you hours every week. No subscriptions, no credit cards, just code and free tools working together.

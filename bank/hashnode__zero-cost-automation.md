# Zero-cost automation

# Building a Zero-Cost Automation Engine with n8n and GitHub Actions

I used to spend hours every week manually copying data from a Google Sheet into a CRM, then emailing a client, and finally updating a project management board. It was tedious, error-prone, and boring. Then I decided to build a zero-cost automation engine using tools that didn’t require a credit card or a monthly subscription. The result? A system that runs 24/7, costs me exactly $0, and handles the repetitive grunt work while I focus on strategy.

Here is exactly how I built it, the specific tools I used, and the one trade-off you need to accept.

### The Core Stack

My automation stack relies on three free-tier components that play nicely together:

1.  **n8n (Self-Hosted):** This is the brain. Unlike many competitors, n8n offers a generous free tier for self-hosting. I run it on a small VPS or even a Raspberry Pi at home. It connects to over 200 apps via webhooks and API calls.
2.  **GitHub Actions:** This is the scheduler and executor. It triggers workflows based on time (cron jobs) or events. It’s perfect for running scripts at specific intervals without paying for a server that’s always on.
3.  **Make.com (Free Tier) or Zapier (Free Tier):** For simple, one-way data transfers (like "when a new row is added to Sheet A, post to Slack"), I use the free tier of Make or Zapier. They handle the API connections so I don’t have to write code for every single integration.

### Step 1: Setting Up the Trigger

I started with a simple problem: I needed to monitor a Google Sheet for new entries. Instead of writing a complex script to poll the Google Sheets API every 5 minutes (which wastes resources), I used n8n’s native Google Sheets node.

I configured the trigger to watch for "New Row" events. When a new row appeared, n8n would capture the data and pass it to the next step. This eliminated the need for a separate scheduler for this part of the workflow.

### Step 2: Processing the Data

Once the data was in n8n, I needed to transform it. For example, if the sheet contained a customer’s email and name, I wanted to format a personalized message.

I used n8n’s "Code" node to write a simple JavaScript snippet. This allowed me to manipulate the data precisely. For instance, I could trim whitespace, capitalize names, or check if an email address was valid using a regular expression. This step is crucial because it ensures the data going into the next stage is clean and consistent.

### Step 3: Executing the Action

The final step was to send the formatted data to its destination. In my case, I used the Gmail node in n8n to send an email. I configured the SMTP settings to use my personal Gmail account. Since I was self-hosting n8n, I had full control over the environment, which meant I could handle authentication securely without relying on third-party OAuth flows that might expire.

### Step 4: Scheduling with GitHub Actions

For tasks that needed to run on a schedule (like "every Monday at 9 AM"), I used GitHub Actions. I created a simple YAML file that defined a cron job. This job would trigger a script that called my n8n webhook. This approach is powerful because GitHub provides ample free minutes for public repositories, and even private repositories get a generous allowance.

### The One Honest Limitation

The trade-off with this zero-cost stack is **maintenance**. When you use a managed service like Zapier, they handle server updates, security patches, and uptime. When you self-host n8n or run scripts on GitHub Actions, you are responsible for the infrastructure. If your VPS goes down, your automations stop. If a API changes its endpoint, your workflow breaks. You need to be comfortable checking logs and debugging errors. It’s not "set and forget," but it is "set and own."

### Why This Works

This setup is ideal for freelancers, small teams, or individuals who want to automate without committing to a monthly fee. It’s scalable, too. If your volume grows, you can upgrade your VPS or use more GitHub Actions minutes, but the core logic remains the same.

I’ve saved myself at least 5 hours a week by automating these tasks. The initial setup took about a weekend, but the time savings have been immediate and ongoing. If you’re looking to cut costs and gain control over your workflows, this is the way to start.

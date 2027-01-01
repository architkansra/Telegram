# Zero-cost automation

# Zero-Cost Automation: Running Workflows Without Paying for SaaS

I automate repetitive tasks using tools that cost nothing. Not a trial. Not a freemium plan that cuts off after 100 runs. I mean zero dollars, month after month.

The setup I rely on combines three layers: self-hosted workflow software, free scheduled compute, and glue code.

First, I run n8n inside Docker on an old laptop that sits on a shelf. It cost me nothing extra because I already owned the hardware. The laptop handles webhooks, RSS feeds, and form submissions. A typical workflow watches a webhook URL, parses the incoming JSON, and appends a row to a Google Sheet using n8n’s built-in Google Sheets node. No cloud subscription required.

Second, I use GitHub Actions for timed jobs that need to run in the cloud. The free tier gives 2,000 minutes per month for private repositories, which is enough for daily or hourly checks. I have one action that fetches a public API endpoint every six hours, compares the response to the previous run, and sends me an email if the data changed. The workflow file lives in `.github/workflows/` and triggers on a `schedule` cron expression.

Third, I write small Python scripts for logic that does not fit a visual builder. One script monitors a specific folder on my computer, renames incoming PDFs based on their content, and moves them to an archive directory. It runs through the system’s native task scheduler—cron on Linux, Task Scheduler on Windows—so no third-party service is involved at all.

When I connect these pieces, I use webhooks as the glue. n8n exposes a public URL, GitHub Actions sends an HTTP POST to that URL when a condition is met, and n8n executes the downstream steps. The entire chain costs nothing to run.

The honest trade-off is maintenance. Because everything is self-hosted or scripted by me, there is no support team to restart a crashed container or fix a broken API integration. If the laptop loses power or a Docker image stops pulling, the automation halts until I intervene. Zero cost means I am the sysadmin, the developer, and the on-call engineer.

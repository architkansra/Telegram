# Zero-cost automation

# Zero‑Cost Automation

I have built a reliable workflow that runs without paying a cent for services. In this article I describe the exact tools I use, the steps I followed, and the numbers that show how little I spend. The approach works whether you are a solo creator or a small team.

## Step‑by‑step setup

1. **Choose a free workflow engine** – I use n8n Community Edition. It can be installed on a free tier of a cloud provider (e.g., AWS Free Tier) or run locally in a Docker container. The Docker image is about 150 MB and starts in under a minute.

2. **Create a Google account for storage** – I link n8n to a Google Sheet that holds data for my automations. The sheet is free up to 5 million cells, which is more than enough for most personal tasks.

3. **Add a trigger** – In n8n I add a "Google Sheets – New Row" trigger. This fires each time a new row appears in the sheet.

4. **Define the action** – I connect the trigger to a "Email – Send Email" node. The email is composed with templated fields pulled from the sheet, such as the subject line and body text.

5. **Test and schedule** – I run a single test execution, verify that the email arrives correctly, then enable the workflow. Because the trigger is event‑driven, the workflow runs only when new data appears, consuming no compute time otherwise.

6. **Monitor usage** – n8n’s free tier allows up to 1,000 execution minutes per month. My typical usage is under 200 minutes, well within the limit.

## Concrete numbers and tools

- **n8n**: open‑source, self‑hosted, Docker image size 150 MB.
- **Google Sheets**: free up to 5 million cells; I use a sheet with 3 columns and 200 rows.
- **Email node**: sends via Gmail SMTP; no extra cost beyond the free Gmail account.
- **Execution minutes**: 1,000 per month free; my average consumption 150 minutes.

## Honest limitation

The free tier imposes a hard cap on execution minutes. If my workload spikes, I must either accept delayed runs or upgrade to a paid plan, which defeats the zero‑cost goal. This trade‑off means I keep the workflow simple and avoid heavy‑weight processes that would consume many minutes.

## Why it works

Because the system relies on event‑driven triggers and free cloud resources, there is no recurring bill. The only ongoing cost is the time spent setting up the nodes and maintaining the Docker container. The workflow can be replicated for tasks such as data entry, notification dispatch, or simple report generation, all without any subscription fees.

Feel free to adapt the steps to your own tools; the core idea is to use a free, self‑hosted engine and free SaaS services, then keep an eye on the usage limits that define the true cost of “zero‑cost” automation.

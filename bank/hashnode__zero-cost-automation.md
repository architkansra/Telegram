# Zero-cost automation

# Zero‑Cost Automation

I automate repetitive work without spending a cent, using a combination of free services and simple scripts.

## Identify the task
I look for a manual, repeatable step that takes at least five minutes each time. For example, I pull new blog post titles from an RSS feed and add them to a Google Sheet, then send a notification to my phone.

## Choose a free platform
I use **n8n** running in a free Docker container on a low‑cost VPS (the VPS costs $0 because the provider offers a free tier). n8n’s community edition has no usage fees and supports unlimited workflows.

## Build the workflow
1. Add an **RSS** node configured with the feed URL.
2. Connect the RSS node to a **Google Sheets** node; I select the spreadsheet and the worksheet where titles will be logged.
3. Add a **Telegram** node (free) to send a message with the new title.
4. Save the workflow; n8n’s UI lets me test it instantly.

## Schedule the run
I set the workflow to execute every hour using n8n’s built‑in scheduler. The scheduler runs in the background without needing a separate cron job, and it respects the free tier’s unlimited executions.

## Verify the result
After the first run, I open the Google Sheet and see the new title in row 12. The Telegram notification appears on my phone within seconds, confirming the chain works.

## Concrete numbers and tools
- **n8n**: free, open‑source, runs in Docker.
- **Google Sheets**: free with a personal Google account, stores up to 10 million cells.
- **Telegram bot**: free, sends messages to a personal chat.
- **VPS**: free tier from a major cloud provider, 1 CPU, 1 GB RAM, enough for the workflow.
- **Execution time**: each run takes about 30 seconds, well under the free tier’s 1 second per execution limit.

## One honest limitation
The free tier of the VPS limits the total CPU seconds per month, so if I increase the workflow frequency beyond a few runs per hour, the container may be throttled. I mitigate this by keeping the schedule at one run per hour, which stays comfortably within the free allowance.

## Trade‑off
Using free tools means I rely on community support rather than dedicated customer service; troubleshooting sometimes takes longer when a node behaves unexpectedly. However, the cost savings and full control over the code outweigh the support drawback for my use case.

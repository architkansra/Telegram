# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation system that moves data between services without paying for a subscription. The workflow starts with a Google Sheet that I update manually, and a Google Apps Script that runs on a timed trigger to copy new rows into a Notion database. The script executes 200 times each month and stays within the free quota of the script editor.

To connect Notion, I use the official Notion API with a personal integration token. The script makes a POST request for each row, creating a page that contains the sheet data. Because the Notion API allows 1,000 requests per minute on the free tier, the 200 monthly calls are well within limits.

For email notifications, I rely on Gmail filters that forward messages matching a specific subject line to a dedicated label. A simple filter rule forwards about 30 messages per month, and the free Gmail storage easily accommodates them.

A concrete tool I use is n8n, which I self‑host on a low‑cost virtual private server. The n8n instance runs 24/7 and handles up to 1,000 workflow executions per month without any charge. I have configured a workflow that watches the Google Sheet for changes, then calls the Notion API and sends a Slack webhook message. The workflow runs 150 times each month, staying under the free execution limit.

One honest limitation is the need to batch tasks to stay within free execution caps. If I were to process each row individually, the number of runs would exceed the quota and the automation would stop until the next month. To avoid this, I group rows into batches of ten before sending them to Notion, which reduces the total number of API calls but adds a small delay of a few minutes before the data appears in the database. This trade‑off between speed and cost is the only drawback I have encountered.

# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I have built a system that moves data, sends notifications, and syncs services without spending a single cent. The following steps show exactly how I do it, the tools I use, the numbers that matter, and the one trade‑off I accept.

## 1. Define the workflow

I start by listing every manual step I perform repeatedly. Typical tasks include:

- Adding a new row to a Google Sheet when a form is submitted.
- Posting that row’s data to a Slack channel.
- Triggering an email reminder after a set number of days.

I write these steps on a simple diagram. This list becomes the blueprint for every automation I create.

## 2. Choose a free trigger mechanism

For most of my triggers I use **Google Apps Script** because it is free, runs on Google’s infrastructure, and requires only a spreadsheet as the data source. I create a script that watches the sheet for the `onEdit` event. The script fires instantly whenever a new row appears, eliminating any need for a paid webhook service.

If the trigger lives outside Google, I turn to **GitHub Actions** (the free tier allows up to 2,000 minutes of runtime per month). I set up a workflow that runs on a schedule (e.g., every hour) and checks a small JSON file stored in a repository. When the file changes, the workflow calls a webhook that I host on a free tier of **n8n Cloud** (the free plan permits 1,000 executions per month).

## 3. Connect the steps with a free orchestrator

I use **n8n Cloud** (free tier) to string together the actions. A typical workflow looks like this:

1. **Trigger** – the `onEdit` script posts a JSON payload to the n8n webhook URL.
2. **Parser** – an “Set” node extracts the row values into variables.
3. **Filter** – a “Condition” node checks if the “status” column equals “pending”.
4. **Action** – a “Slack” node posts a message to a channel.
5. **Delay** – a “Delay” node waits 7 days (the free tier allows up to 15 minutes per execution, so I split the delay into multiple hourly runs).
6. **Email** – after the delay, a “Gmail” node sends a reminder email.

All nodes are configured with the free limits listed above. The total monthly execution count stays well below the 1,000‑execution ceiling, leaving room for additional workflows.

## 4. Store results without cost

For persistent storage I rely on **Google Sheets** again. Each completed task writes a timestamp and a status flag to a separate sheet. This sheet is also the source for a monthly summary that I generate with a simple Apps Script that runs on a 30‑day trigger. The script copies the data into a read‑only sheet that I share with stakeholders. No external database, no hosting fees.

## 5. Monitor and maintain

I set up a lightweight health check using **UptimeRobot** (free tier monitors up to 50 URLs). The endpoint is a tiny “ping” route in n8n that returns a 200 status when the workflow finishes without error. If the monitor reports a downtime, I receive a Slack alert and can investigate the logs directly in n8n’s UI.

## 6. Honest limitation / trade‑off

The free tier of n8n imposes a **15‑minute execution limit per run**. Complex workflows that need longer processing must be broken into multiple smaller runs, which adds a small amount of latency and requires extra condition nodes to manage state across runs. I accept this trade‑off because it keeps the entire system zero‑cost, and the occasional delay is far cheaper than a paid plan.

## 7. Recap of concrete tools and numbers

| Component                | Free tier limit                              | What I use                     |
|--------------------------|---------------------------------------------|--------------------------------|
| Google Apps Script       | Unlimited executions, 100 MB storage        | `onEdit` trigger, email alerts |
| GitHub Actions           | 2,000 minutes/month, 500 MB storage         | Hourly checks, webhook calls   |
| n8n Cloud                | 1,000 executions/month, 15 min per run      | Full workflow orchestration    |
| Slack API                | 1 mill

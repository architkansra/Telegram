# Zero-cost automation

# Zero-Cost Automation

I have built a fully automated workflow without spending a dime, using only free services and a little self‑hosted software.

## Pick a trigger

I start with a free source that generates an event. Common choices are:

- A new response in a Google Form.
- An email arriving in a Gmail inbox.
- A new item in an RSS feed.

Each of these services offers a free tier with no usage limits for typical personal or small‑team workloads.

## Capture the event

For the Google Form route I use **Google Apps Script**. I open the script editor attached to the Form, write a short function that fires on form submit, reads the payload, and posts it to a webhook URL. The script runs on Google’s free servers, so there is no cost.

If I prefer email, I create a Gmail filter that forwards matching messages to a dedicated label, then use a simple **Zapier** free applet (or the newer **IFTTT** free plan) to watch that label and invoke a webhook.

## Orchestrate the steps

I run **n8n** on a free‑tier cloud instance (the free tier of Railway or Fly.io gives me a small VM with enough resources for light automation). n8n is open source, so the software itself costs nothing. In n8n I:

1. Add an “Webhook” node that receives the payload from the trigger.
2. Connect a “Google Sheets” node to write the data to a spreadsheet I own.
3. Add a “Slack” node (free tier) to post a notification.
4. Optionally insert a “Delay” node if I need a pause between steps.

All nodes are free; the only limitation is the compute quota of the underlying VM, which the free tier of the provider supplies.

## Schedule recurring work

For tasks that must run on a regular basis (e.g., pulling analytics data), I use **GitHub Actions**. I create a workflow file in a repository that contains a cron‑style trigger (e.g., “at 02:00 UTC”). The workflow runs a Python script stored in the repo; the script fetches data from a public API and writes the result to a Google Sheet via the Apps Script endpoint I built earlier. GitHub Actions provides 2,000 minutes of execution time per month at no charge, which is sufficient for most lightweight jobs.

## Verify and monitor

I set up a simple health check in n8n: a “No Op” node that runs every hour and sends a ping to a free uptime monitoring service (UptimeRobot free tier). If the workflow stops, I receive an email alert. All monitoring tools listed have free plans that cover basic usage.

## One honest limitation

The free tier of GitHub Actions caps total execution minutes per month. If my scheduled jobs exceed that limit, the workflow will pause until the next month’s quota resets. To avoid this, I keep each run under a few minutes and split long processes into multiple steps.

## Trade‑off

Running n8n on a free‑tier VM means I must manage the server’s uptime and occasional restarts. While this keeps costs at zero, it adds a small operational overhead compared with a fully managed, paid service.

---

With these tools — Google Apps Script, n8n, GitHub Actions, and free webhook services — I have a zero‑cost automation pipeline that handles form submissions, email processing, data logging, and scheduled reports. The setup is reproducible, transparent, and works whenever the underlying services remain available.

# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation pipeline that moves data from a Google Form to a Slack channel and logs the activity in a Google Sheet. The whole system runs on free services and a small self‑hosted instance.

## Step 1 – Choose a trigger  
I use a Google Form that anyone can fill out. The form is free, and each submission creates a webhook URL that n8n can poll.

## Step 2 – Deploy n8n  
I run n8n on a free‑tier cloud VM (Oracle Cloud always‑free). The instance provides 3 GB RAM, 1 CPU, and unlimited storage for the workflow files. The free tier allows 1,000 executions per month, which is more than enough for personal or small‑team use.

## Step 3 – Build the workflow  
1. **Google Forms node** – set to “ polling interval 5 minutes”. This node reads new responses without any cost.  
2. **Slack node** – configured with a free Slack workspace webhook. It posts a short message to a channel each time a form is submitted.  
3. **Google Sheets node** – appends a row with the response data to a sheet that I own. The free Google account provides unlimited sheets and rows.

Each node runs within the free execution quota, so the total monthly executions stay well under the 1,000 limit for typical personal traffic.

## Step 4 – Test and iterate  
I sent a test submission, verified that the Slack message appeared, and checked that the row was added to the sheet. Adjusting the polling interval or adding a filter node costs nothing and improves relevance.

## Honest limitation  
The free tier caps the number of executions per month. If usage spikes, the workflow will pause until the quota resets, which is a trade‑off between cost and reliability. For high‑volume needs, a paid plan or a self‑hosted solution with your own server resources becomes necessary.

# Zero-cost automation

# Zero‑Cost Automation  

I have built a zero‑cost automation pipeline that runs entirely on free tools, letting me handle repetitive tasks without paying for SaaS subscriptions. The system is constructed from a handful of scripts, open‑source platforms, and free tiers of cloud services, each chosen for its no‑charge model and ease of integration.

## Identify the repetitive tasks  

The first step is to list every manual action that consumes time each week. In my workflow I handle:

- Syncing new form responses from Typeform into a Google Sheet (≈300 rows per day)  
- Sending a daily summary email to my team (500 messages per month)  
- Updating a project board on Trello whenever a GitHub issue is closed (≈120 updates per month)  

## Choose free tools  

1. **Google Apps Script** – I write a script that watches the Typeform webhook and appends rows to a Google Sheet. The script runs on Google’s free tier, so there is no cost.  
2. **GitHub Actions** – A workflow triggers on the `issues` event, pulls the issue number, and calls the Trello API to move the corresponding card. GitHub Actions offers 2,000 free minutes per month, more than enough for my usage.  
3. **n8n (self‑hosted)** – I run n8n on a low‑cost VPS (the base plan is free for up to 1,000 executions per month). The workflow extracts data from the Google Sheet, formats it, and posts to a Slack channel via an incoming webhook.  
4. **Python + cron** – A small Python script runs on a Raspberry Pi at home. It queries the Trello API every hour, checks for overdue tasks, and sends a concise SMS via the free tier of Twilio (the first 100 messages per month are free).  

## Concrete steps  

### Step 1 – Set up the webhook  
I create a webhook URL in Typeform and configure Google Apps Script to receive POST data. The script parses the JSON payload, extracts the response fields, and writes a new row to the sheet using the `appendRow` method.

### Step 2 – Build the GitHub Action  
In the repository’s `.github/workflows` folder I add a YAML file:

```yaml
name: Update Trello
on:
  issues:
    types: ["closed"]
jobs:
  move-card:
    runs-on: ubuntu-latest
    steps:
      - name: Run script
        run: |
          curl -X POST "https://api.trello.com/1/cards/${{ github.event.issue.number }}/id/${{ secrets.TRELLO_LIST_ID }}/id/${{ secrets.TRELLO_BOARD_ID }}" \
            -d "key=${{ secrets.TRELLO_KEY }}" \
            -d "token=${{ secrets.TRELLO_TOKEN }}" \
            -d "pos=bottom"
```

The action runs automatically whenever an issue is closed, costing zero dollars.

### Step 3 – Deploy n8n workflow  
I export the n8n workflow as JSON and import it into my self‑hosted instance. The workflow:

1. Triggers on a timer (every 15 minutes)  
2. Reads the latest 100 rows from the Google Sheet  
3. Filters rows where the “status” column is “pending”  
4. Sends a formatted message to Slack via an incoming webhook  

Because n8n runs on my VPS, there is no per‑execution charge; the only limitation is the free execution quota, which I stay well under by keeping the schedule

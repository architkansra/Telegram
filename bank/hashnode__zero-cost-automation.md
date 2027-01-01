# Zero-cost automation

# Zero‑Cost Automation

I needed a way to automate a repetitive workflow without spending a dime. Below is the exact setup I use, with concrete tools, numbers, and steps that work regardless of when you read this.

## 1. Capture the trigger  
I create a new row in a Google Sheet whenever a form is submitted. The sheet lives in the free tier of Google Workspace, so there is no cost.

## 2. Run the processing script  
I write a short Python script that reads the new row, performs the required calculations, and writes the result back to the same sheet. The script runs on GitHub Actions, which offers a free tier with 2,000 minutes of execution time per month. I schedule the workflow to start **once per hour**, which consumes roughly 30 minutes of the free quota, leaving plenty of room for other tasks.

```yaml
name: Hourly Automation
on:
  schedule:
    - cron: '0 * * * *'   # runs at minute 0 of every hour
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run script
        run: python process.py
```

The script itself is only 45 lines and uses the Google Sheets API, which is also free up to 10,000 reads/writes per day.

## 3. Notify the result  
After the script finishes, I send a Slack message via an incoming webhook. The webhook is free for the standard tier, and the message is delivered in under 10 seconds. I also have the script write a timestamped log entry to the same Google Sheet, so I have a full audit trail without any extra service.

## 4. Visual monitoring  
I build a simple Google Data Studio dashboard that pulls directly from the Google Sheet. The dashboard updates automatically whenever a new row appears, giving me instant visibility. This dashboard is completely free and requires no additional hosting.

## 5. One honest limitation  
The free tier of GitHub Actions caps the total execution minutes at 2,000 per month. If my workflow needs to run more frequently than hourly, I must either reduce the frequency or accept that the automation will pause once the limit is reached. This trade‑off means I cannot guarantee uninterrupted execution for very high‑volume use cases without purchasing a paid plan.

---

By combining Google Sheets, GitHub Actions, Slack webhooks, and Data Studio, I have a fully functional, zero‑cost automation pipeline that handles data capture, processing, notification, and monitoring. The only constraint is the monthly execution minute quota, which I manage by keeping the schedule modest. This setup remains effective months later, providing a reliable backup that can be republished whenever needed.

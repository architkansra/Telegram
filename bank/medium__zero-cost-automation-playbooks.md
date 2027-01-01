# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: Three Workflows I Run for Free

The first automation I built copied rows from a Google Sheet to a Trello card every time a status changed to "Ready." It cost nothing, ran for two years without me touching it, and saved me about four hours of manual copying each month. I have since replaced manual repetition with a handful of free-tier workflows. Here are the three playbooks I actually use, with the exact tools, limits, and steps.

## Playbook 1: Sheet-to-Task with Google Apps Script

**Tool:** Google Sheets + Google Apps Script (free with any Google account)

**What it does:** Watches a spreadsheet for new rows and sends them to a task manager as checklist items.

**Steps:**

1. Open your Google Sheet. Click Extensions > Apps Script.
2. Delete the default code and paste a bound script that listens for `onEdit` or runs on a time-driven trigger.
3. In the script, reference the sheet by ID, grab the last row, and use the `UrlFetchApp` service to POST the row data to your task manager’s webhook endpoint.
4. Click the clock icon in the Apps Script editor to add a trigger. Set it to run every hour or on form submit.
5. Authorize the script when prompted. Google will show an unverified app warning; click Advanced > Go to [project name] (unsafe) because you wrote the code yourself.

**Concrete numbers:** I use this to move 30 to 50 new leads per week from a intake sheet into a task board. It removes roughly 90 minutes of manual data entry monthly.

**Honest limitation:** Google Apps Script has a daily execution quota and a maximum runtime of six minutes per trigger. If your dataset grows past a few thousand rows, the script will time out or hit quota, and you will need to batch the logic or move to a different platform.

## Playbook 2: Email-to-Spreadsheet with Make.com

**Tool:** Make.com (formerly Integromat), free tier

**What it does:** Scans a Gmail inbox for specific messages and logs them into a Google Sheet.

**Steps:**

1. Create a Make account and start a new scenario.
2. Add the Gmail module > Watch Emails. Connect your Gmail account. Set the filter to only look at unread messages with a subject line containing a keyword you control, such as "INVOICE."
3. Add a Google Sheets module > Add a Row. Map the sender, subject, received date, and body text to specific columns.
4. Add a Router after the Gmail module. One route goes to Google Sheets. The other route goes to an Email module that sends a confirmation reply to the sender.
5. Set the scenario to run every 15 minutes. Turn it on.

**Concrete numbers:** The free tier gives you 1,000 operations per month. My scenario uses roughly 400 operations monthly to log about 200 invoices. I have not paid for Make in 18 months.

**Trade-off:** The free tier limits you to two active scenarios at a time. If you need more, you must disable one or upgrade.

## Playbook 3: Scheduled Report with GitHub Actions

**Tool:** GitHub Actions, free tier

**What it does:** Runs a small script on a schedule and emails or messages the output.

**Steps:**

1. Create a private or public repository on GitHub.
2. Add a Python script (or bash script) to the repo that pulls data from an API you already use and formats it into plain text.
3. Create a folder at `.github/workflows/` and add a YAML file named `report.yml`.
4. In the YAML, set `schedule:` with a

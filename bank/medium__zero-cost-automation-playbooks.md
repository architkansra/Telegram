# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: The $0 Stack I Use to Run Repeat Work

The first automation I built copied form submissions into a spreadsheet and emailed me when a new row appeared. It cost nothing, ran while I slept, and saved me about five hours a week. I have not paid for an automation tool since.

Here are the three playbooks I actually run, the exact tools and limits I work within, and where each one breaks.

## The ground rules

Zero-cost does not mean unlimited. It means I stay inside free tiers and self-hosted open-source tools. My stack is:

- **Gmail** and **Google Sheets** (free personal account)
- **Google Apps Script** (built into Sheets, no separate account)
- **Make.com** free tier (1,000 operations per month)
- **n8n** self-hosted on a spare machine (free software; I pay only for electricity and hardware I already own)

If a playbook needs more than 1,000 operations a month, I either move it to Apps Script or I do not run it. That constraint keeps the system honest.

## Playbook 1: Form submission to action log

I use a Google Form as the intake. Every submission lands in a connected Google Sheet. An Apps Script trigger watches that sheet and sends me a Gmail message the moment a new row is added.

The script is about 20 lines. It grabs the timestamp, name, and request type from the row, then sends an email with the subject line `New intake: [name]`. I do not check the form manually. I check my inbox.

**Concrete numbers:** The form gets roughly 12 submissions per week. Without this, I would open the sheet, sort by date, and copy details into a task list. That took about 20 minutes per submission. Now it takes zero minutes, and nothing sits unread for more than a few minutes.

**The trade-off:** If someone submits the form while my Google account is rate-limited, the trigger can skip a row. I check the sheet once a day as a backup.

## Playbook 2: Inbox triage to spreadsheet

I route specific emails—receipts, vendor confirmations, and support replies—into a Google Sheet using Make.com free tier.

The workflow watches a Gmail label. When a message arrives with that label, Make extracts the sender, subject, and date, then appends a row to a tracking sheet. It also adds a link back to the email thread. I review the sheet once a day instead of digging through search results.

**Concrete numbers:** Make’s free tier allows 1,000 operations per month. This playbook uses about 180 operations per month, leaving room for two more small workflows. I process roughly 60 tagged emails per month.

**The trade-off:** If Gmail changes how labels trigger, or if I cross the operation limit, the scenario stops silently. I get no alert unless I build a separate watchdog scenario, which costs more operations.

## Playbook 3: Weekly report assembly without meetings

Every Sunday evening, a self-hosted n8n instance pulls data from three Google Sheets, calculates totals, and drafts an email in Gmail. It does not send the email; it leaves it in my drafts folder with the subject line `Weekly numbers – [week]`. I open it, verify the math, and hit send.

n8n runs on an old laptop I keep plugged in. The software is free. I only pay for the power the laptop draws, which I was already paying for because the machine was sitting idle.

**Concrete numbers:** The draft contains three tables and a summary line. Building it by hand used to take me 45 minutes on Sunday. Now it takes three

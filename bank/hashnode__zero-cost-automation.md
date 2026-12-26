# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

In my experience, you can automate repetitive tasks without spending a dime. Here’s how I set it up.

## Identify the repetitive task  
I look for anything that requires the same manual steps more than a few times a week. Common examples are:  

- Gathering new leads from a web form and adding them to a spreadsheet.  
- Sending a daily summary email to my team.  
- Updating a project board when a file is uploaded to cloud storage.

## Choose a free tool  

I have used three tools that require no payment:  

1. **IFTTT** – free tier lets you create applets that connect web services.  
2. **Google Apps Script** – a built‑in JavaScript environment for Google Sheets, Docs, and Gmail.  
3. **Local cron jobs** – scheduled tasks on any Linux/macOS machine, no cost beyond the electricity you already pay.

## Set up the trigger  

### Using IFTTT  
I create an applet that fires when a new email arrives in a specific Gmail label. The trigger step is “New email matching search query”. I then add an action “Add row to Google Sheet”. The whole applet runs in the cloud, so my computer stays idle.

### Using Google Apps Script  
I open a Google Sheet, click “Extensions → Apps Script”, and write a simple function:

```javascript
function onFormSubmit(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Data');
  sheet.appendRow([e.values[0], e.values[1], new Date()]);
}
```

I then attach this function to the “On form submit” trigger in the script editor. No external service is needed.

### Using cron  

I write a shell script that runs a Python scraper and writes the output to a CSV file. The script looks like:

```bash
#!/bin/bash
python3 /home/user/scraper.py >> /home/user/log.txt 2>&1
```

I make the file executable (`chmod +x`) and add a line to my crontab:

```
0 8 * * * /home/user/run_automation.sh
```

The job runs every day at 08:00. Because the schedule is expressed in absolute units (hours, days), the automation works no matter when you read this guide.

## Concrete numbers and tools  

- **IFTTT**: up to 3 active applets on the free plan.  
- **Google Apps Script**: unlimited triggers for a personal Google account.  
- **Cron**: runs as long as the machine is powered on; no extra cost.  
- **Python**: the only requirement is a working interpreter, which is free on all major OSes.

## One honest limitation  

The free tier of IFTTT caps the number of applets at three. If you need more connections, you must either consolidate tasks into a single applet or switch to a self‑hosted solution such as a cron job, which demands that the computer stay on and be reachable.

## Workflow example  

I needed a daily backup of my project folder. I created a cron job that runs at midnight:

```bash
0 0 * * * tar -czf /home/user/backups/project_$(date +\%F).tar.gz /home/user/projects
```

The command compresses the folder and stores the archive with a date‑stamped name. The script runs without any external service, so there is zero cost beyond the storage space already allocated to my account.

## Steps to get started  

1. List the tasks you repeat.  
2. Pick the simplest free tool that integrates the services you use.  
3. Write a tiny

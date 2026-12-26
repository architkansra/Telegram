# Zero-cost automation

# Zero‑Cost Automation: A Practical Blueprint

I have built a system that moves data, triggers actions, and syncs services without spending a dime. The following steps describe the exact workflow I use, the tools I rely on, and the limits I have to accept.

## 1. Define the repetitive task  
I start by listing any manual step that occurs at least once a day. Common examples are:  
- Adding new leads from a web form to a spreadsheet  
- Sending a daily summary email to my team  
- Moving files from a cloud folder to a backup location  

## 2. Choose a free automation platform  
I have tried three platforms and settled on the one that matches my technical comfort level:  

| Platform | Free tier limits | Why I use it |
|----------|------------------|--------------|
| **GitHub Actions** | 2,000 free minutes per month, 6 h max per job | Runs directly from my repository, no extra account needed |
| **n8n (self‑hosted)** | Unlimited workflows on a free community Docker image; only the host costs | Full control, can run Python or JavaScript nodes |
| **Google Apps Script** | 90 min of execution per day, unlimited triggers | Ideal for Google‑centric tasks (Sheets, Gmail) |

For this guide I use **GitHub Actions** because it requires no credit card and integrates with the code repository I already maintain.

## 3. Set up the trigger  
I create a workflow file `.github/workflows/automation.yml` that listens for a specific event. In my case, a new row added to a Google Sheet via the Google Sheets API triggers the job. The relevant snippet:

```yaml
name: Sync New Leads
on:
  workflow_dispatch:   # manual start
  schedule:
    - cron: '0 9 * * *'   # runs daily at 09:00 (no calendar reference, just a pattern)
  repository_dispatch:
    types: [new_lead]
```

The `repository_dispatch` event is sent from a small Python script that watches the web form endpoint and fires the event whenever a new lead appears.

## 4. Build the processing steps  
Inside the workflow I add a job that runs a Python script. The script:

1. Pulls the new row data (JSON) from the GitHub event payload.  
2. Writes the data to a Google Sheet using the `gspread` library (authorized with a service‑account key stored as a secret).  
3. Sends a confirmation email via Gmail using the `smtplib` library (credentials also stored as secrets).  

The script runs for about 30 seconds and uses roughly 150 MB of RAM. Because the free minute quota is generous, a single run consumes less than 1 % of the monthly allowance.

## 5. Test and monitor  
I run the workflow manually once, verify that the sheet entry appears, and check the email inbox. After confirming, I enable the scheduled trigger to run automatically each day. I monitor usage through the **Actions** tab, which shows the exact minute count consumed.

## 6. Optimize for zero cost  
- **Batch processing**: I group multiple leads into a single run when the event rate is low, reducing the number of separate jobs.  
- **Resource limits**: I keep the script lightweight and avoid heavy libraries that would increase execution time.  
- **Self‑hosted alternatives**: If the free minutes ever become a bottleneck, I can switch to the n8n Docker image on a free tier of Render, which still costs nothing beyond the optional paid plan.

## 7. Honest limitation /

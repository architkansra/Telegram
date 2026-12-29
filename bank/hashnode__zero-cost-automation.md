# Zero-cost automation

# Zero-Cost Automation

I automate repetitive tasks without spending a dime. Below is the exact workflow I use, with concrete tools, numbers, and steps that work regardless of when you read this.

## 1. Identify a repetitive task  
I needed to pull the daily sales total from a web form and add it to a Google Sheet. The manual process took about five minutes each day.

## 2. Choose a free platform  
I used **Google Apps Script** because it runs inside Google Sheets, requires no hosting cost, and provides a built‑in time‑driven trigger. The script runs on Google’s servers, so there are no server fees.

## 3. Write the script  
The script is 15 lines of JavaScript and performs three actions:

1. **Fetch** the CSV export URL of the sales form (`UrlFetchApp.fetch(url)`).
2. **Parse** the CSV into a two‑dimensional array.
3. **Append** the new row to the sheet (`sheet.appendRow(row)`).

The entire function executes in under 2 seconds per run.

## 4. Set up the trigger  
In the script editor I click **Triggers → Add Trigger**, select the function, choose **Time‑driven**, and set the frequency to **Every hour**. The free tier of Google’s infrastructure handles this without any charge.

## 5. Test and monitor  
I run the function manually once, verify that the new row appears correctly, then let the hourly trigger take over. To catch failures, I added a simple check that sends an email via `GmailApp.sendEmail` if the fetch returns a non‑200 status.

## 6. Document and share  
I keep a concise README in a public GitHub repository, describing the script, the trigger schedule, and how to modify the URL if the form changes. The repo also includes a one‑click “Deploy” button that creates a copy of the script in the reader’s own Google account.

## 7. Real‑world numbers  
- **Script execution time:** ≤ 2 seconds per run.  
- **Google Sheets capacity:** 10,000 rows without noticeable slowdown.  
- **Google Apps Script free quota:** 90 minutes of execution per day, far exceeding the hourly schedule.  
- **GitHub repository:** 0 cost, unlimited public repos, and 2,000 minutes of Actions per month (unused in this workflow).

## Limitation / Trade‑off  
The main trade‑off is **reliance on Google’s service availability**. If Google experiences an outage, the hourly trigger cannot run, and the data will not be appended until the service resumes. This is a acceptable compromise for a zero‑cost solution, but it means the automation is not 100 % fault‑tolerant. 

By following these concrete steps, anyone can set up a completely free automation pipeline that runs continuously, requires no manual intervention, and scales to thousands of rows of data.

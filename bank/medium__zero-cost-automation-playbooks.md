# Zero-cost automation playbooks

# Zero‑Cost Automation Playbooks

I have built a set of zero‑cost automation playbooks that run on free tiers of widely available services. Each playbook follows a simple three‑step pattern: define the trigger, choose a free tool, and map the data flow.

## 1. Capture Form Submissions without a Paid Form Service  
- **Trigger:** Google Form (free) sends an email when a respondent submits.  
- **Tool:** Use Gmail filters to forward the email to a Zapier free trigger (Zapier Free allows 100 tasks per month).  
- **Action:** Zapier parses the email body, extracts the fields, and appends a new row to a Google Sheet (free).  
- **Result:** All form data lives in a spreadsheet without paying for a premium form builder.  

## 2. Sync New Contacts to a CRM  
- **Trigger:** A new row added to the Google Sheet (step 1).  
- **Tool:** Make (formerly Integromat) free plan (1,000 operations per month).  
- **Action:** Make reads the row, formats the contact data, and calls the free API of HubSpot CRM (free tier).  
- **Result:** Contact information appears in HubSpot automatically, eliminating manual data entry.  

## 3. Generate Weekly Summary Emails  
- **Trigger:** A time‑based schedule in Make (free) runs every 7 days.  
- **Action:** Make queries the Google Sheet for rows added in the past week, aggregates key metrics (count, total sales, etc.), and populates an email template in Gmail.  
- **Result:** A concise summary lands in my inbox each week without any manual copy‑pasting.  

## 4. Auto‑Archive Attachments from Email  
- **Trigger:** New email with the label “Archive” in Gmail (free).  
- **Tool:** Use a Python script hosted on GitHub Actions (free tier) that runs daily.  
- **Action:** The script scans the email, downloads any attachment to a Google Drive folder (free 15 GB), and marks the email as read.  
- **Result:** All attachments are stored centrally without purchasing extra storage.  

## 5. Notify Team of Critical Alerts  
- **Trigger:** A webhook is posted by a free monitoring service (UptimeRobot free) when a site goes down.  
- **Tool:** Zapier free trigger receives the webhook.  
- **Action:** Zapier sends a concise Slack message (free tier) to a dedicated channel.  
- **Result:** The team receives real‑time alerts without paying for a premium monitoring solution.  

### Concrete Steps to Replicate  
1. **Create a Google Sheet** named “Automation Hub”. Add columns: Date, Source, KeyData, Notes.  
2. **Set up a Google Form** linked to that sheet. Test a submission to verify the row appears.  
3. **Open Zapier** (free account). Create a Zap:  
   - Trigger: “New Email Matching Search” → enter the Gmail filter for the form confirmation email.  
   - Action: “Create Spreadsheet Row” → select the Google Sheet.  
4. **Open Make** (free account). Build a scenario:  
   - Module 1: “Google Sheets – Watch Rows”.  
   - Module 2: “HubSpot – Create Contact”. Map fields from the sheet to HubSpot.  
   - Save and enable the scenario.  
5. **For the weekly summary**: In Make, add a “Scheduler” module set to “Every 7 days”. Follow with a “Google Sheets – Search Rows” module filtered by the date column, then a “Gmail – Send Email” module using a templated body.  
6. **Python script on GitHub Actions**:  
   - Create a new repository, add a `main.py` that uses the Gmail API to list messages with the “Archive” label, downloads attachments to Drive, and updates the email status.  
   - In the repository settings, enable Actions and set a workflow that runs `python main.py` on a `schedule` trigger (daily).  
7. **Slack notification**: In Zapier, add a “Send Channel Message” action to the Slack workspace, using the webhook payload from UptimeRobot.  

### One Honest Limitation  
The free tiers impose hard caps: Zapier limits to 100 tasks per month, Make to 1,000 operations, and GitHub Actions to 2,000 minutes per month. When the volume of automations grows, these caps become a bottleneck, forcing a trade‑off between expanding the playbook and staying within the free limits.  

These playbooks demonstrate that powerful automation can be assembled without spending a dime, using only the free tiers of reputable services and a few lines of code. The approach is repeatable, transparent, and fully under your control.

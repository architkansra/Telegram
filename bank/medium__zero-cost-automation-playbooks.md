# Zero-cost automation playbooks

# Three Zero-Cost Automation Playbooks I Still Run

The most useful systems in my stack cost exactly zero dollars to operate. They are not clever. They are boring, reliable, and built entirely from free tiers and native features. Here are three I still run, with the exact tools, steps, and the one limitation each one carries.

## Playbook 1: Lead Capture to Follow-Up in Under Five Minutes

**Tools:** Google Forms, Google Sheets, Zapier free tier (100 tasks per month), Gmail.

**The flow:** A prospect fills out a Google Form. The response lands in a sheet. A Zap fires on each new row, sends a templated Gmail reply, and writes a "sent" timestamp back into the sheet.

**Setup steps:**

1. Build the form with three fields: name, email, what they need.
2. Link responses to a new sheet with columns: Timestamp, Name, Email, Need, Followed Up.
3. In Zapier, create a Zap with trigger "New Spreadsheet Row in Google Sheets."
4. Action one: "Send Email in Gmail" using a template with merge fields for name and need.
5. Action two: "Update Spreadsheet Row" to stamp the Followed Up column with the current time.

**Numbers:** Setup took me about 45 minutes the first time. It now saves roughly two hours a week of manual follow-up, and the free Zapier tier covers about 60 leads per month before I hit the cap.

**The limitation:** The 100-task monthly cap is real. Once a lead count spikes, the Zap pauses silently and leads wait. I check the Zapier task history every Monday as a habit to catch this.

## Playbook 2: One Weekly Content Database to Five Scheduled Posts

**Tools:** Notion free plan, Make.com free tier (1,000 operations per month), Buffer free plan (three channels).

**The flow:** I write five short posts once a week in a Notion database. Make watches that database, formats each row, and pushes them to Buffer as scheduled drafts across three channels.

**Setup steps:**

1. Create a Notion database with columns: Post Text, Channel, Scheduled Time, Status.
2. In Make, build a scenario triggered by "Watch Database Items" in Notion.
3. Add a filter: only process rows where Status equals "Ready."
4. Map Post Text and Scheduled Time into Buffer's "Create Update" module.
5. Set the row Status to "Scheduled" after success.

**Numbers:** The weekly writing session is about 40 minutes. Scheduling by hand used to take another 30. Make's free tier covers my volume with room to spare, roughly 400 operations a month.

**The limitation:** Buffer's free plan supports only three channels. Adding a fourth means either paying or running a second, separate scheduling path. I kept it at three and dropped the least useful channel, which honestly cost me nothing in results.

## Playbook 3: Unpaid Invoice Reminders With No Subscription

**Tools:** Google Sheets, Google Apps Script (free, built into Sheets).

**The flow:** A sheet lists invoices with columns: Client, Amount, Due Date, Paid, Last Reminder. A time-based trigger runs a script daily. If an invoice is unpaid and 7 days past due, it sends a reminder. At 14 days, it sends a firmer one. It never sends twice in the same week.

**Setup steps:**

1. Create the sheet with the columns above and one row per invoice.
2. Open Extensions, then Apps Script, and paste a script that loops through rows, checks dates, and calls MailApp.sendEmail.
3. Add a daily time-driven trigger at 8

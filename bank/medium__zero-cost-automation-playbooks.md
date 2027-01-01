# Zero-cost automation playbooks

# Three Zero-Cost Automation Playbooks I Use for Online Income

I automate parts of my online income without paying a cent for software. Not a trial. Not a freemium tier that nags me to upgrade. Zero dollars.

For the last few years, I have run a small stack of free automations that handle lead capture, content distribution, and payment follow-ups. They save me roughly five hours of manual work every week. Below are the exact playbooks I use, including the tools, the steps, and the numbers behind them.

---

## Playbook 1: The Lead Logger

**Tools:** Google Forms, Google Sheets, Google Apps Script  
**Cost:** $0

I use a simple intake form for new client inquiries. Instead of copying form responses into a CRM by hand, I built a script that sorts and notifies me automatically.

**Steps:**

1. Create a Google Form with fields for name, email, budget, and project type.
2. Link the form to a Google Sheet so responses land in a tab called "Raw Responses."
3. Open Extensions > Apps Script in that sheet.
4. Paste a script that reads the newest row, checks if the budget is greater than $1,000, and if so, copies the row to a second tab called "Hot Leads" and sends me an email with the subject line "New Hot Lead: [Name]."
5. Set a trigger in Apps Script to run the function on every form submission.

**The numbers:** I capture about 40 leads a month this way. Roughly 12 of them clear the $1,000 threshold and get routed to the hot-lead tab. The script executes in under two seconds. I have not missed a high-value inquiry because it sat unread in a form dashboard.

---

## Playbook 2: Content Distribution Without Manual Posting

**Tools:** Make.com (free tier), RSS feed, Twitter, LinkedIn  
**Cost:** $0 (within the 1,000 operations monthly limit)

Whenever I publish a new article, I want it shared across social platforms without opening each app separately.

**Steps:**

1. Grab the RSS URL from your blog or publication.
2. In Make.com, create a new scenario with an RSS module set to "Watch items."
3. Add a router with two paths: one to Twitter (via the Twitter module) and one to LinkedIn (via the LinkedIn module).
4. Map the RSS item title and link to the post text fields.
5. Set the scenario to run every 15 minutes.

**The numbers:** Make’s free tier gives 1,000 operations per month. Each published article costs about three operations (one RSS check, two social posts). I publish eight articles a month, so this playbook uses roughly 24 operations. The rest of my allowance covers smaller scenarios.

---

## Playbook 3: Automated Payment Follow-Up

**Tools:** Google Sheets, Google Apps Script, Gmail  
**Cost:** $0

Late payments are the fastest way to kill cash flow, but I hate sending the same reminder email manually.

**Steps:**

1. Maintain a Google Sheet with columns: Client Name, Invoice Number, Amount Due, Due Date, Status, and Last Reminder Sent.
2. Write an Apps Script that scans the sheet for rows where Status is "Unpaid" and Due Date is less than today.
3. If the difference between today and Last Reminder Sent is greater than three days, the script sends a polite payment reminder from Gmail and updates the Last Reminder Sent cell.
4. Install a time-driven trigger to run the script every morning at 8:00 AM.

**The numbers:** I track about 18 active invoices at any given time. This script sends an average of two reminders

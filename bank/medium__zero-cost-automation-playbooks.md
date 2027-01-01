# Zero-cost automation playbooks

# Three Zero-Cost Automation Playbooks I Built and Still Use

The first automation I built moved form submissions into a spreadsheet and sent me a text message. It cost nothing, took about twenty minutes to set up, and still runs without me touching it. Since then, I have added two more playbooks to the same stack. Together they handle lead capture, content distribution, and invoice follow-up across my side projects. None of them require a paid subscription.

Here are the exact playbooks, the tools I use, and the numbers behind them.

## Playbook 1: Form Submission to Spreadsheet and Instant Alert

This is the foundation. When someone fills out a contact form on one of my sites, their details land in a Google Sheet and I get an immediate alert on my phone. No manual copying, no checking the inbox to see if a lead came in.

**Tools:** Google Forms, Google Sheets, Google Apps Script

**Steps:**
1. Create a Google Form with the fields you need (name, email, message, etc.).
2. Click the Responses tab and link the form to a new Google Sheet.
3. In the sheet, open Extensions > Apps Script.
4. Paste a simple trigger script that fires `onFormSubmit`. The script grabs the form values, appends them to the sheet (they usually appear automatically, but the script lets you format or clean the data), and uses `MailApp.sendEmail` or `SmsApp` to push a notification to your email or SMS gateway.
5. Save the project, authorize it, and set the trigger to run on form submit.

**Numbers from my setup:** I process roughly 150 to 200 submissions per month across two forms. Setup time was under thirty minutes. Monthly cost: zero. Time saved: about five hours a month that I used to spend copying data and checking for new leads.

## Playbook 2: RSS Feed to Social Queue

I run a small blog and a newsletter. Instead of manually copying new posts to social accounts, I built a pipeline that watches an RSS feed and queues the updates for distribution.

**Tools:** n8n (self-hosted on a Raspberry Pi or an old laptop), RSS node, HTTP Request node, free social webhooks or email digest

**Steps:**
1. Install n8n using Docker on hardware you already own. If the machine is already running for other purposes, the marginal cost is effectively zero.
2. Add an RSS Read node and point it at your blog’s feed URL.
3. Set the poll interval—mine checks once every six hours.
4. Connect an HTTP Request node that posts the title, excerpt, and link to a webhook. I use a free webhook URL from a messaging platform or send the payload to an email address that feeds into a social scheduler’s free inbox channel.
5. Add an IF node so the workflow only fires on new items, using a static n8n workflow variable to store the last processed item link.

**Numbers from my setup:** The pipeline monitors three feeds. It has pushed roughly 120 pieces of content over the last year without a single manual repost. Monthly cost: zero (beyond electricity I was already paying for). Time saved: roughly twenty minutes per post, which adds up to about forty hours a year.

## Playbook 3: Unpaid Invoice Follow-Up Sequence

When a client hasn’t paid by the due date, I used to send reminder emails by hand. Now a spreadsheet triggers a gentle sequence automatically.

**Tools:** Google Sheets, Google Apps Script, Gmail

**Steps:**
1. Create a sheet with columns: Client Name, Invoice Number, Amount Due, Due Date, Status, Reminder Count, Last Contacted.
2. Write an Apps Script function that reads the sheet, compares today’s date against the Due Date column, and flags anything overdue

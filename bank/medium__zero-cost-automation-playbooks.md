# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks I Run on $0 a Month

The first automation I built cost me zero dollars and saved me roughly four hours a week. It was a Google Sheet that watched a form inbox and emailed me whenever a submission contained the word "urgent." I wrote it on a Sunday, and it has been running without interruption since. That experience taught me that automation is not about buying software; it is about connecting tools you already have access to.

Below are the playbooks I actually use. All of them operate within free tiers, and none require a credit card to start.

## Playbook 1: Form Triage to Email and Spreadsheet

This is the workhorse I use for intake. When someone submits a form, the script checks the response, logs it to a spreadsheet, and sends me an email only if it meets specific criteria.

**Tools:** Google Forms, Google Sheets, Google Apps Script, Gmail  
**Cost:** $0  
**Setup time:** About 20 minutes

**Steps:**

1. Create a Google Form with fields for name, email, message, and priority (dropdown: Low, Medium, High).
2. Link the form to a Google Sheet so responses are collected automatically.
3. Open the sheet, go to Extensions > Apps Script, and paste a trigger script bound to `onFormSubmit`.
4. In the script, read the submitted row. If the priority column equals "High," use `GmailApp.sendEmail()` to send yourself an alert with the submitter's details and a link to the row.
5. Set up a trigger in the Apps Script editor so the function runs on form submit.

**Concrete details:** The script is about 25 lines. It processes each submission in under two seconds. On a free Google account, you can send up to 100 emails per day through Apps Script, which is enough for most individual or small-team intake flows. I have run this exact setup for low-volume client onboarding without ever hitting a quota.

## Playbook 2: RSS Feed to Social Cross-Post

I follow a handful of industry blogs and newsletters. Instead of manually sharing new articles, I built a pipeline that watches an RSS feed and posts new items to social accounts.

**Tools:** Self-hosted n8n, RSS node, HTTP Request node, Twitter API v2 free tier, LinkedIn API  
**Cost:** $0 (if you host n8n on a free cloud tier or an old laptop)  
**Setup time:** About 45 minutes

**Steps:**

1. Install n8n using Docker on a free-tier cloud instance or a spare machine at home.
2. Add an RSS Read node and enter the feed URL. Set it to poll every 10 minutes.
3. Add an IF node to compare the item's publication date against the last run timestamp so you only process new items.
4. Add an HTTP Request node configured to POST to `https://api.twitter.com/2/tweets` using your bearer token. Map the article title and link into the tweet body.
5. Add a second HTTP Request node for LinkedIn if you want cross-posting there as well.
6. Save and activate the workflow.

**Concrete details:** I monitor three feeds with this workflow. It uses roughly 1,500 n8n executions per month, which fits inside the self-hosted free model because you are only limited by your own hardware. The Twitter free tier allows 1,500 posts per month, so this automation alone does not come close to the ceiling.

## Playbook 3: Scheduled Website Uptime Check

I manage a few small sites and do not want to discover downtime from a customer complaint. This playbook pings a URL and alerts me if it fails.

**Tools:** GitHub Actions

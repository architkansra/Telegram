# Zero-cost automation

# Zero-Cost Automation for Online Earnings: My Free-Tool Stack

I automate my online earning pipeline using only free tools. I spend about three hours a month maintaining it, and it handles the repetitive work that used to take me ten hours a week. The system runs on a schedule, pushes notifications to my phone, and logs everything in a spreadsheet I can check from any device.

Here is the exact stack I use, what each piece costs, and how I connect them.

## The Free Tools I Rely On

**Google Apps Script**  
Cost: $0  
This is the engine. I write simple JavaScript functions that run inside Google Sheets. Apps Script lets me set time-driven triggers—hourly, daily, or weekly—without renting a server. I use it to read rows from a sheet, format them, and push them elsewhere.

**GitHub Actions**  
Cost: $0 for public repositories (2,000 free minutes per month)  
I use this for heavier tasks that Apps Script cannot handle, such as running a Python script to parse public data or hit an API. A workflow file in `.github/workflows/` tells GitHub to run the script on a cron schedule. The output gets committed back to the repo or sent to a webhook.

**Make (formerly Integromat)**  
Cost: $0 for the core tier (1,000 operations per month)  
This is the glue between apps. I build visual scenarios: when a new row appears in Google Sheets, send a message to Telegram, or add a contact to a mailing list. I stay under the monthly operation limit by filtering out junk data before it reaches paid modules.

**Telegram Bot API**  
Cost: $0  
I created a bot with BotFather and use it as a free alert system. When automation finishes a job—success or failure—it sends me a message. No email inbox to check, no SMS fees.

**Notion**  
Cost: $0 for personal use  
I keep a free Notion database as a lightweight CRM. It stores product links, commission rates, and outreach status. My automation appends new rows there via Make, so I never manually copy-paste lead info.

## A Concrete Workflow Example

I run an affiliate tracking routine that costs nothing to operate:

1. A public form dumps new lead data into a Google Sheet.
2. An Apps Script trigger fires every 30 minutes. It checks the sheet for rows marked "pending."
3. For each pending row, the script sends an HTTP request to a Make webhook.
4. Make validates the email format, then adds the lead to my Notion database and sends me a Telegram message with the lead's name and source.
5. Once a week, a GitHub Action runs a script that exports the Notion database to CSV and emails it to me using a free SMTP relay.

I process roughly 400 leads per month this way. The entire stack runs while I sleep.

## One Honest Limitation

Free tiers have hard ceilings. Make’s 1,000 operations per month sounds like a lot, but a single scenario with five modules counts as five operations per record. If my lead volume spikes, I hit the limit quickly and the automation stops until the next billing cycle. I have to monitor usage and trim unnecessary steps, which means the system is not entirely "set and forget." It works best for steady, low-volume flows rather than high-traffic campaigns.

## How to Start Without Spending Money

1. Pick one repetitive task you do manually at least once a week.
2. Map the data movement: where it starts, where it needs to end up, and what triggers the move.
3. Build the first leg in Google Apps Script or Make using only their free plans.
4

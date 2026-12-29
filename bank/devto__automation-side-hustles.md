# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I have built a side hustle that runs largely without my constant presence. The core of the system is a set of three Python scripts that pull data from public APIs, process it, and push the results into a Google Sheet via the gspread library. The scripts are scheduled with a simple cron job on a low‑cost VPS; they execute at regular intervals and write a new row each time.

To connect external services, I rely on Zapier. From a trigger in Stripe (when a payment is successful), Zapier creates a new row in the same Google Sheet, then automatically sends a Slack notification to my work channel. I have also set up a Make (formerly Integromat) scenario that watches the Google Sheet for new entries, formats the data, and posts a concise summary to a Discord channel. This workflow reduces manual entry and ensures that the audience receives up‑to‑date information without me having to open a browser.

My tool stack includes:
- Python 3.11 with requests, pandas, and gspread
- A 512 MB VPS running Ubuntu 22.04, costing $5 per billing cycle
- Zapier free tier for up to 100 tasks per month, upgraded to the Starter plan when volume grows
- Make’s free plan for up to 1,000 operations per month
- Google Workspace (personal) for the spreadsheet, and a Discord webhook for notifications

Steps I follow to keep the automation reliable:
1. Write a script that fetches the required data, cleans it with pandas, and appends a row to the sheet using gspread.
2. Test the script manually, then add it to the cron schedule (e.g., every six hours).
3. In Zapier, create a “New Payment” trigger, map the payment fields to the spreadsheet columns, and enable the Slack action.
4. In Make, set the watch module on the sheet, use the “Parse JSON” module to format the summary, and connect the Discord webhook.
5. Review the execution logs weekly (about two hours) to catch any failed runs or API changes.

The system delivers a steady income stream that covers the VPS fee and a portion of my living expenses, allowing me to focus on content creation rather than routine data entry.

One honest limitation is the cost of the automation platform. As the number of tasks grows, the subscription fees for Zapier and Make can become a noticeable expense, eating into the profit margin if the volume of transactions does not increase proportionally. Balancing automation volume with platform pricing is essential to maintain a healthy side‑hustle.

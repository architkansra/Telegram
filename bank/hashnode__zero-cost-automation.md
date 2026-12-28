# Zero-cost automation

# Zero-Cost Automation: How I Run My Workflows for $0

I used to copy-paste form submissions into a spreadsheet every Monday morning. It took twenty minutes, and I always forgot one row. After the third time I missed a lead, I decided to stop doing it by hand. I also decided I would not pay for the privilege of stopping. I built my automation stack using only free tiers, open-source tools, and hardware I already owned.

Here is what I actually run, what it costs, and where it breaks.

## The tools I use

I rely on three tools that cost nothing to operate at my volume.

**Google Apps Script**  
This is a JavaScript-based environment that lives inside Google Workspace. It is free with a Google account. I use it to move Gmail attachments into Google Drive and log the metadata in a Google Sheet. The script triggers every six minutes via a built-in clock trigger. No server, no credit card, no installation.

**GitHub Actions**  
GitHub gives free minutes for automation runners. For private repositories, the allowance is generous enough for small personal jobs; for public repositories, it is effectively unlimited. I run a Python script on a schedule that checks a public webpage for changes and sends a Discord webhook when the content updates. It runs once a day at 09:00 UTC. I have never hit the free limit.

**Self-hosted n8n**  
n8n is a visual workflow tool similar to Zapier or Make, but it is fair-code and can be self-hosted. I run it in a Docker container on an old laptop that sits on my desk. Because I host it myself, the software license is free. I connect webhook triggers from free-tier form services to Google Sheets and Slack incoming webhooks. The only cost is the electricity the laptop already uses.

## A workflow I built from scratch

The first automation I ever finished was a Gmail-to-Drive archiver. Here are the exact steps.

1. Open a Google Sheet.  
2. Click Extensions > Apps Script.  
3. Delete the default code and paste a script that searches Gmail for `from:notifications@example.com has:attachment`, iterates through the results, saves each PDF to a specific Drive folder, and appends a row to the sheet with the filename, date, and sender.  
4. In the Apps Script editor, click the clock icon on the left sidebar to add a trigger.  
5. Choose the function, select "Time-driven," set it to "Every 6 minutes," and save.  
6. Authorize the script when Google prompts you. It will ask for permission to read Gmail and write to Drive.

That single workflow removes roughly thirty minutes of manual work every week. It has run continuously for months without me touching it.

## What I automate now

- Incoming invoices are saved to Drive and logged in a sheet automatically.  
- Price changes on a vendor page trigger a Discord message so I do not have to check manually.  
- Form submissions from a free-tier form builder create rows in a master spreadsheet and notify a Slack channel.  
- A daily script backs up a small database to a private GitHub repository.

None of these require a paid SaaS subscription. The combined monthly cost is zero dollars.

## The honest limitation

Free tiers are not infinite. GitHub Actions has minute limits, Google Apps Script has daily execution quotas, and self-hosting n8n means I am the on-call engineer. When the laptop loses power or an API changes its response format, the workflow breaks and nobody alerts me except the missing data. I trade money for maintenance time, and I accept that trade because the volume is low enough to fix by hand when something fails.

## How to start

Pick one repetitive task

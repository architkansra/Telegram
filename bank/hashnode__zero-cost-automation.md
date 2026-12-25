# Zero-cost automation

# Zero-Cost Automation

I have built a system that moves data, triggers notifications, and syncs services without paying a cent. The core of my setup runs on free tools, and I can share the exact steps I follow.

## Choose the right free services

- **Gmail** – I use the built‑in filter and forwarding feature to capture incoming messages.
- **Google Sheets** – I create a spreadsheet that will hold the data I need to process. I set up an “Import” formula that pulls the email content into a new row each time a filter fires.
- **n8n** – I run n8n on a small DigitalOcean droplet that costs $5 per month, but the droplet is covered by my existing cloud credit, so the cost is effectively zero for me. The n8n Docker image starts in under two minutes, and I can access the UI at `http://my‑ droplet‑ip:5678`.
- **IFTTT** – I use the free IFTTT account to connect Google Sheets to Slack. The free tier allows 5 applets, which is more than enough for my needs.
- **GitHub Actions** – For periodic clean‑up scripts, I rely on GitHub Actions. The free tier gives me 2000 minutes of runner time each month, which is ample for the simple cron jobs I schedule.

## Build the workflow

1. **Set up the email trigger**  
   I open Gmail filters and create a filter that matches the subject line “Invoice”. The filter forwards those emails to a dedicated Gmail address I control.

2. **Capture the data in Google Sheets**  
   In the spreadsheet, I add a column named “Timestamp”. The formula `=NOW()` updates automatically, giving me a time reference without me having to type anything.

3. **Create the n8n workflow**  
   - I open the n8n UI, click “+Add New Workflow”, and select “Google Sheets” as the trigger node.  
   - I configure the node to watch the specific sheet and column where the email data lands.  
   - I add a “Set” node that extracts the fields I need (subject, sender, body) and maps them to variables.  
   - I connect the “Set” node to a “Slack” node. In the Slack node I paste the message template I use: “🧾 *{{subject}}* from *{{sender}}* – {{body}}”.  
   - Finally, I add a “Google Sheets” “Update Row” node that writes a confirmation flag back to the sheet.

4. **Test the flow**  
   I send a test email with the subject “Invoice”. Within seconds, the n8n workflow fires, the Slack channel shows the formatted message, and the spreadsheet gets a new row with a “Processed” flag.

## One honest limitation

The free tier of IFTTT caps the number of applets at five, and each applet runs only a limited number of times per month. When I exceed that limit, the Slack notifications stop until the next month’s reset. To work around this, I keep the number of active applets low and rely on n8n for the heavy lifting, which has no strict usage cap beyond the underlying cloud credit.

## Why this works for anyone

- **No subscription fees** – All the services I use have a free tier that covers my volume.  
- **Transparent steps** – I can list the exact nodes, formulas, and settings, so you can replicate the process without guessing.  
- **Scalable** – Adding more rows or extra Slack channels only requires a few more n8n nodes; the free minutes on GitHub Actions stay sufficient for occasional scripts.  
-

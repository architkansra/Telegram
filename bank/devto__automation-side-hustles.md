# Automation side hustles

Let me continue writing.

# Automation Side Hustles

I have turned repetitive digital tasks into a small but reliable income stream by building simple automations that run in the background. The core of my setup is a Google Sheet that collects leads, a Python script hosted on a free tier of Render that processes each row, and a Zapier workflow that pushes approved entries into a Mailchimp list. I spend about four hours setting up the initial flows and then roughly an hour each week to monitor them.

**Step 1 – Spot a repeatable task**  
Identify a manual process that takes at least fifteen minutes each time you do it, such as extracting contact information from a form and adding it to a spreadsheet. My first automation handled the same fifteen‑minute task of copying data from a Typeform response into a Google Sheet.

**Step 2 – Choose a platform**  
I evaluated three options: Zapier (no‑code, $20 per month for the Starter plan), Make (formerly Integromat, free up to 1,000 operations), and a custom Python script (free hosting). I opted for Zapier because it required the least coding and integrated directly with the apps I already used.

**Step 3 – Build the workflow**  
1. Create a new Zap in Zapier.  
2. Set the trigger to “New Form Response” in Typeform.  
3. Add an action “Create Spreadsheet Row” in Google Sheets.  
4. Insert a filter step that only continues if the “Email verified” field equals true.  
5. Add a second action “Send Email” in Mailchimp to confirm the lead.  

The entire Zap runs in under ten seconds per response and costs about $20 monthly after the free tier.

**Step 4 – Test and iterate**  
I submitted three test entries, verified that each row appeared in the sheet, and confirmed that the email was sent. After confirming the flow, I turned the Zap on and let it run unattended.

**Step 5 – Monitor and scale**  
I check the Google Sheet once a week to ensure no rows are stuck, and I review Mailchimp reports to gauge engagement. When the volume grows, I add a second Zap that forwards rejected entries to a Slack channel for manual review.

**Numbers and tools**  
- **Google Sheets**: free, used for data storage.  
- **Zapier**: $20/month, handles up to 2,000 tasks.  
- **Mailchimp**: free for up to 2,000 contacts, used for automated email confirmations.  
- **Render**: free tier for the Python script, processes each row with a 2‑second average runtime.  

**Result**  
The side hustle now generates roughly five hundred dollars in recurring revenue without any ongoing manual effort beyond the weekly check‑in.

**Limitation**  
The main trade‑off is the initial time investment; setting up the automation requires a solid understanding of the chosen platform and a willingness to troubleshoot mapping errors. If you lack that technical comfort, the learning curve can eat into the profit you hope to make.

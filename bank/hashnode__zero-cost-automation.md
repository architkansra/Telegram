# Zero-cost automation

# Zero-Cost Automation  

I have built a system that moves data, triggers notifications, and syncs files without paying a single cent. The following guide shows the exact tools, numbers, and steps I use, along with the one limitation I accept.

## Pick a free workflow engine  

I installed n8n Community Edition on a $5‑per‑month VPS. The free edition allows up to 1,000 executions per month and includes a visual editor, HTTP requests, and built‑in connectors.  

*Step 1*: Create a free account on the VPS provider, spin up a Debian 11 droplet, and allocate 1 GB RAM.  
*Step 2*: Run `docker pull n8nio/n8n` and start the container with `docker run -p 5678:5678 n8nio/n8n`.  
*Step 3*: Open a browser at `http://your‑ip:5678`, log in with the default admin credentials, and set a strong password.

## Connect a Google Form to a Google Sheet  

I need a quick way for participants to submit their email addresses.  

*Step 4*: In n8n, add a “Google Forms” trigger node. Choose the “New Form Submission” event and select the form I created.  
*Step 5*: Add a “Google Sheets” action node. Map the “Email” field from the trigger to the “Email” column in a spreadsheet I prepared.  
*Step 6*: Test the workflow; the first submission appears in the sheet within seconds.  

## Send a confirmation email via Mailgun  

I want an automatic thank‑you message.  

*Step 7*: Insert a “Mailgun” action node. Use the “Send Email” operation, set the recipient address from the sheet, and compose a short template.  
*Step 8*: Enable the workflow. Each new form entry now triggers a confirmation email without any manual step.

## Sync a CSV file to Dropbox  

I keep a master CSV on my computer and need it backed up.  

*Step 9*: Add a “Google Drive” trigger node that watches a specific CSV file in my Drive folder.  
*Step 10*: Add a “Dropbox” action node. Map the file content to a file named with the same timestamp in my Dropbox folder.  
*Step 11*: Save and enable. The file is copied automatically whenever I replace the source CSV.

## Track execution counts  

I monitor how many times each workflow runs.  

*Step 12*: In the n8n UI, open the “Execution History” panel. The free tier shows a total count that never exceeds 1,000. When the count approaches the limit, I pause non‑essential workflows or increase the VPS plan.

## One honest limitation  

The free tier caps total executions at 1,000 per month. When a sudden surge of form submissions occurs, the workflow may stop until the next month resets. I accept this trade‑off because the cost remains zero and the system still handles the majority of my needs.

## Summary  

I have a fully automated pipeline that:  

- collects form data,  
- writes it to a spreadsheet,  
- emails a confirmation, and  
- backs up a CSV file.  

All of this runs on a $5 VPS, uses only free tiers, and requires no recurring subscription fees. The only constraint is the execution cap, which I manage by monitoring usage and adjusting workflow activity.

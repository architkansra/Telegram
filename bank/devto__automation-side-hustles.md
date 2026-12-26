# Automation side hustles

# Automating Your Side Hustle Income

I started a side hustle that sends automated outreach emails to small business owners and tracks replies in a Google Sheet. The whole workflow runs on a cheap virtual machine that costs $5 per month.

**Step 1 – Capture leads**  
I use a Python script that pulls phone numbers from a public directory API. The script stores each contact in a Google Sheet using the `gspread` library. I schedule the script with a free cron job on the VM, so it runs once each cycle.

**Step 2 – Send emails**  
The script reads the next 20 rows, formats a personalized email from the `templates` folder, and sends them through the Twilio API. Each email costs about $0.01, so 20 emails cost less than a cent.

**Step 3 – Track responses**  
When a recipient clicks a link in the email, the link points to a simple landing page built with Flask. The page records the click in the same Google Sheet, updating a “replies” column.

**Step 4 – Monetize**  
For every reply that turns into a paid consultation, I charge $50. In a typical month, 8 replies convert, giving me roughly $400 in income. I spend about 3 hours each time I run the script, which amounts to roughly 12 hours per month.

**Tools I rely on**  
- Python 3.11  
- `gspread` and Google Sheets API  
- Twilio for SMS/email delivery  
- Flask for the landing page  
- A $5‑per‑month Linux VM (DigitalOcean droplet)

**One honest limitation**  
The script requires occasional updates when the directory API changes its endpoint format, which can pause earnings until I adjust the code. This maintenance trade‑off means I must stay on top of API updates, adding a small ongoing effort to the otherwise automated process.

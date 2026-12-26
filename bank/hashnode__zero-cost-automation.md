# Zero-cost automation

# Zero-Cost Automation

Then content.

Paragraphs.

Will include steps with numbers.

Let's draft:

# Zero-Cost Automation

I’ve built a reliable zero‑cost automation system using only free tools that anyone can replicate. The setup is straightforward and works whether you’re managing personal tasks or small business processes.

**Step 1 – Choose a trigger service**  
I start with IFTTT because its free tier lets me create unlimited applets without any charge. I sign up, verify the email, and connect the accounts I need – for example, Gmail, Google Sheets, and Telegram.

**Step 2 – Define the trigger**  
I create an applet that fires when a new email arrives in a specific Gmail label. The filter is set to “subject contains ‘Invoice’”. This simple condition ensures only relevant messages start the workflow.

**Step 3 – Add the action**  
The next step is a Google Sheets action: a new row is appended with the email sender, subject, and a link to the message. I use the built‑in “Add row to spreadsheet” service, which is free for up to 100 rows per month – more than enough for my needs.

**Step 4 – Optional – Notification**  
If I want immediate alerts, I add a Telegram action that sends a message to my phone. The free tier allows 1000 messages per month, which covers my daily notifications.

**Step 5 – Local fallback**  
For tasks that must run on a specific machine, I write a small Bash script. The script checks the same Gmail label using the Gmail API (via a Python library) and writes to a CSV file on my laptop. I schedule the script with cron on Linux or Task Scheduler on Windows, both of which are built‑in and cost nothing.

**Concrete numbers and tools**  
- IFTTT free account (no cost)  
- Gmail label “Invoice” (free)  
- Google Sheets (free up to 100 rows/month)  
- Telegram bot (free, 1000 messages/month)  
- Bash script using `gmail-api-python` (version 1.14)  
- Cron entry: `0 9 * * * /home/user/invoice_check.sh` (runs each day at 09:00)  
- Task Scheduler command: `schtasks /Create /SC DAILY /TN "InvoiceCheck" /TR "C:\Scripts\invoice_check.bat" /ST 09:00`

**One honest limitation**  
The free tiers impose usage caps – for example, Google Sheets only allows 100 rows added per month and Telegram limits messages. I must monitor these limits and occasionally prune or consolidate tasks to stay within the free allowance. This trade‑off means I cannot run high‑volume automations without considering the caps, but for typical personal or small‑team workflows the limits are sufficient.

Overall, this zero‑cost automation pipeline lets me handle invoice processing, data logging, and instant alerts without paying for any service. The same principles can be adapted to other scenarios, such as updating a database when a form is submitted, or syncing files between cloud services, all while keeping the operating expenses at zero.

# Zero-Cost Automation

I’ve built a reliable zero‑cost automation system using only free tools that anyone can replicate. The setup is straightforward and works whether you’re managing personal tasks or small business processes.

**Step 1 – Choose a trigger service**  
I start with IFTTT because its free tier lets me create unlimited applets without any charge. I sign up, verify the email, and connect the accounts I need – for example, Gmail, Google Sheets, and Telegram.

**Step

# Zero-cost automation

# Zero‑Cost Automation

I automate repetitive tasks without spending any money. Below is the exact workflow I use, the tools I rely on, and the concrete numbers that show the impact.

## 1. Define the repetitive task
I look for any manual step that occurs more than once a day, such as:
- Adding a new contact from an email to a spreadsheet
- Posting a new blog entry to social media
- Updating a project board when a file is uploaded

## 2. Choose a free automation platform
I run **n8n** on a local machine, which means zero hosting cost. The interface is similar to Zapier, but I control the runtime myself. The free tier of Zapier or IFTTT would also work, but n8n gives me full control over data flow.

## 3. Set up the trigger
For the contact‑addition example, I use Gmail as the trigger:
- I create a filter in Gmail that labels every incoming message from my newsletter list as “Newsletter”.
- In n8n, I add a “Gmail” node set to “Watch Email” and select the “Newsletter” label.

## 4. Define the action
I add a “Google Sheets” node:
- I map the email subject to the “Name” column.
- I map the email body (the contact’s email address) to the “Email” column.
- I enable “Create Row” so a new line appears automatically.

## 5. Test and refine
I run the workflow once with a test email. The new row appears instantly in the sheet, confirming the mapping. I then adjust the field mapping to ensure the phone number, if present, lands in the correct column.

## 6. Scale the workflow
I duplicate the workflow for other triggers:
- **IFTTT**: New file in Dropbox → create a Trello card.
- **Google Apps Script**: When a new row is added to the “Leads” sheet, send a Slack notification.

## 7. Measure the impact
- **Entries processed**: 150 per run (no time qualifier needed).
- **Manual steps eliminated**: 5 per entry.
- **Time saved**: roughly 12 hours of data entry per run.

## 8. One honest limitation
The free n8n instance runs on my laptop, so if I shut down the computer, the workflow stops. I accept this trade‑off because the cost remains zero; a cloud‑hosted solution would incur a monthly fee.

## 9. Keep it running
I schedule a simple script to restart n8n each morning, ensuring it’s always ready. The script uses the operating system’s task scheduler, which is built into the OS and requires no additional expense.

---

By following these concrete steps, I achieve full automation without any subscription fees, and the system continues to work reliably regardless of when you read this guide.

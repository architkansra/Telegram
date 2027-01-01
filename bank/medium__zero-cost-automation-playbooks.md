# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks: Three Systems I Run for $0

I stopped paying for automation software. I rebuilt my core workflows using free tiers and self-hosted tools, and I now run roughly 1,200 automated tasks a month across client onboarding, content distribution, and invoice follow-ups. My monthly spend for automation is zero dollars.

Here are the exact playbooks I use, the tools I connect, and the numbers behind them.

## Playbook 1: Form submission to client onboarding folder

This is the first automation I built, and it is still the one that saves me the most time. When someone fills out my intake form, I need their data in a spreadsheet, a folder in cloud storage, and a notification in my chat app so I can reply quickly.

**Tools used:** A free form tool, Google Sheets, Google Drive, and a free chat app with a webhook.

**Steps:**

1. Create an intake form with fields for name, email, project type, and budget.
2. Connect the form to a Google Sheet so every submission appends a new row. I use the native integration where available, or a free-tier middleware connector if the form tool does not offer direct Sheets export.
3. Add a second step that creates a folder in Google Drive named after the client and the submission timestamp.
4. Add a third step that sends a message to a private chat channel: "New lead: [Name] — [Project type] — Budget: [Amount]." The message includes a direct link to the folder.

**Numbers:** I process about 40 form submissions per month with this flow. Before automation, I spent roughly 10 minutes per submission copying data and creating folders. That is about 6.5 hours of manual work eliminated every month.

## Playbook 2: Blog post to social preview without manual copying

I publish long-form articles and want a short preview posted to a social channel the moment the post goes live. I do not want to log in, copy the headline, shorten the link, and write a caption by hand.

**Tools used:** An RSS feed from my blog, a free automation platform with a webhook trigger, and a social media API or a free scheduling tool that accepts email-to-post.

**Steps:**

1. Point the automation platform at my blog’s RSS feed.
2. Set the trigger to fire when a new item appears in the feed.
3. Extract the title, excerpt, and URL from the RSS item.
4. Send a formatted message to a social channel or draft it in a free scheduling tool. I include the headline, a one-sentence hook, and the link.

**Numbers:** I publish four posts per month. This playbook cuts the distribution time from roughly 20 minutes per post to under two minutes. That is about 1.2 hours saved monthly, but more importantly, the post goes out immediately instead of sitting in my drafts for three days.

## Playbook 3: Unpaid invoice reminder sequence

Late payments disrupt cash flow, but I do not want to manually track due dates and send reminder emails.

**Tools used:** Google Sheets for tracking invoices, Gmail, and a free automation platform that runs on a schedule.

**Steps:**

1. Maintain a spreadsheet with columns for client name, invoice number, amount, due date, status, and reminder count.
2. Set a scheduled automation to run every morning. It scans the sheet for rows where status is "Unpaid" and the due date is within three days or has passed.
3. If the reminder count is zero, send a polite first reminder. If the count is one and the invoice is overdue, send a second reminder with a late-fee notice. If the count is two, flag the row for my personal follow-up.
4. After each email is sent, increment the reminder count

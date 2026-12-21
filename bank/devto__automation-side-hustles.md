# Automation side hustles

# Automating Your Side Hustle Income

I discovered a way to turn repetitive digital tasks into a steady side income without extra hours. The setup takes a few hours and then runs on its own.

## Choose a simple workflow

- **Form capture** – I use a free Google Form to collect contact information from potential clients. The form is linked to a Google Sheet that records each submission.
- **Data processing** – A short Python script runs automatically. It reads new rows from the sheet, calculates the commission (15 % of the agreed price), and writes the amount to a separate “Revenue” tab.
- **Invoice generation** – The script creates a PDF invoice using the `reportlab` library, names the file with the client’s identifier, and attaches it to an email draft in Gmail.
- **Delivery** – Zapier connects the Google Sheet to the Gmail draft. When a new row appears, Zapier triggers the script, which then sends the email with the attached invoice. The email is set to send immediately, so the client receives the invoice without manual intervention.

## Tools and numbers

- **Google Forms** – free, no setup cost.
- **Google Sheets** – free within the standard Google account limits.
- **Python 3** – installed locally; the script is under 50 lines.
- **reportlab** – a pip‑installable library for PDF creation.
- **Zapier** – the free tier supports up to 100 tasks per month, which is sufficient for a modest volume.
- **Revenue** – with an average of 5 new leads per cycle and a $100 fee per lead, the commission totals about $75 per cycle. After covering the minimal Zapier usage cost, the net side‑hustle earnings are roughly $60 per cycle.

## Steps to replicate

1. **Create the form** – list only the fields you need (name, email, project brief). Enable the “Collect email addresses” option so the data lands directly in a sheet.
2. **Write the script** – import `gspread` to read the sheet, `reportlab` to generate PDFs, and `smtplib` to send emails. Test the script manually with a single row to verify formatting.
3. **Set up Zapier** – choose “Google Sheets – New Spreadsheet Row” as the trigger, and “Webhooks by Zapier – Custom Request” as the action. Point the webhook to a simple endpoint that runs your script (e.g., a small Flask app hosted on a free tier service). Zapier will fire the script each time a new row appears.
4. **Automate email sending** – in the script, after generating the PDF, attach it to the email body and use Gmail’s SMTP server. Zapier can handle the hand‑off if you prefer not to expose the script publicly.
5. **Monitor occasionally** – I check the “Revenue” tab once a week to ensure all commissions are recorded and no errors appear in the email logs.

## Honest limitation

The biggest trade‑off is reliance on third‑party services. If Zapier’s free tier limit is reached or the Gmail API changes, the automation can break, requiring manual re‑configuration. This dependency means you must allocate occasional time to verify that the workflow remains functional, which reduces the “set‑and‑forget” appeal.

## Why it works

The workflow eliminates the need for you to manually enter data, calculate commissions, or draft invoices. By letting the script and Zapier handle each step, you free up a few minutes each cycle to focus on acquiring new leads rather than administrative tasks. The simplicity of the tools keeps the initial investment low, and the clear revenue numbers let you gauge profitability without guesswork.

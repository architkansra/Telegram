# Automation tips

# Automating Repetitive Tasks: A Practitioner's Guide

I have spent years building repeatable systems that free up time for higher‑value work. Below is the exact workflow I use, with concrete tools, numbers, and steps that you can copy today.

## 1. Map the Repetition
I start by listing every manual step that occurs at least once a day. Typical items include:
- Adding a new row to a Google Sheet when a form is submitted.
- Sending a confirmation email with a personalized link.
- Updating a CRM record with the new contact’s details.

## 2. Choose the Automation Engine
I prefer a visual workflow tool for quick prototyping, then migrate to code when volume grows. My current stack is:
- **Zapier** (free tier) for trigger‑action chains.
- **Make (Integromat)** for multi‑step scenarios with error handling.
- **Python 3.11** scripts hosted on a cheap VPS for heavy data processing.

## 3. Build the Trigger
In Zapier I create a “New Row in Google Sheet” trigger. The sheet contains a single tab with the following columns:
| Timestamp | Form ID | Email | Name | Department |
|-----------|---------|-------|------|------------|

I set the trigger to fire only when the **Department** column equals “Sales”. This filter reduces unnecessary runs to roughly **150 rows per day**.

## 4. Define the Action
The first action is a **Webhooks by Zapier** call that POSTs the row data to a Python endpoint. The endpoint URL is `https://myautomation.example.com/process`. I include the following JSON payload:
```json
{
  "form_id": "12345",
  "email": "jane.doe@example.com",
  "name": "Jane Doe",
  "department": "Sales"
}
```
The webhook is configured to retry up to **3 times** with a 30‑second delay between attempts.

## 5. Write the Processing Script
My Python script (run on a 1 CPU, 2 GB RAM VPS) does the following:
1. Validates the incoming JSON (rejects malformed payloads).
2. Looks up the contact in a SQLite database; if not found, it inserts a new record.
3. Calculates a commission based on a fixed 5 % rate and writes the result back to a “Commission” column in the same Google Sheet.

The script processes **200 rows per hour** on average, well within the free tier limits.

## 6. Add a Confirmation Email
After the script finishes, Zapier adds a second action: **Gmail – Send Email**. The email template includes:
- Subject: “Your Sales Submission is Processed”
- Body: “Hi {Name}, your submission has been recorded and the commission of {Commission} has been applied. Expect an invoice shortly.”

I set the email to send only if the script returns a **200 OK** status; otherwise, Zapier logs the error in a separate “Failed Runs” sheet.

## 7. Monitor and Iterate
I enable Zapier’s built‑in analytics:
- **Successful runs:** ~140 per day.
- **Failed runs:** <2 per day, mostly due to temporary network glitches.
- **Average latency:** 45 seconds from form submission to email delivery.

When traffic spikes (e.g., during a product launch), I duplicate the Zap and route half the rows to a second Python instance to avoid throttling.

## 8. Honest Limitation / Trade‑Off
The biggest trade‑off is **latency versus cost**. Each additional step (trigger → webhook → script → email) adds

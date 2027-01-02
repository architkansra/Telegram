# Zero-cost automation

# Zero‑Cost Automation: A Practical Guide

I have built several zero‑cost automation pipelines using only free services and a personal laptop. Below is a step‑by‑step workflow that anyone can replicate without spending money.

## 1. Identify the trigger source
Pick a service that already offers a free webhook or API. In my case, I use a Google Form to capture new entries.

## 2. Create the data store
I open Google Sheets and create a new spreadsheet. The form is set to append each response as a new row in this sheet.

## 3. Write the automation script
I open the script editor from the spreadsheet (Extensions → Apps Script) and paste the following code:

```javascript
function onFormSubmit(e) {
  const email = e.values[1]; // assumes email is in column B
  const subject = "New submission received";
  const body = "A new response was submitted:\n" + JSON.stringify(e.values);
  MailApp.sendEmail(email, subject, body);
}
```

The script runs on Google’s free tier, which allows up to 100 executions per day—more than sufficient for typical usage.

## 4. Set up the trigger
In the Apps Script interface, click the clock icon, choose “Add trigger,” select `onFormSubmit`, and set the event source to “From spreadsheet.” Save the trigger.

## 5. Test the flow
Submit a test response through the Google Form. Within seconds, the script sends an email to the address recorded in column B.

## 6. Optional: Add a second step with IFTTT
If you need to forward the data to another app, create a free IFTTT applet:

- **If**: “New row added” in Google Sheets (free plan).
- **Then**: “Send a notification” to your phone.

The free IFTTT plan checks for updates every 15 minutes, which is acceptable for most non‑time‑critical notifications.

## 7. Monitor and adjust
I review the email logs in the Google Sheet to confirm that each submission triggers the expected action. If a step fails, the script throws an error that appears in the execution log, making troubleshooting straightforward.

## 8. One honest limitation
The free tier of IFTTT imposes a 15‑minute polling interval, so time‑sensitive actions may experience a noticeable delay. For truly real‑time needs, a self‑hosted solution such as n8n on a personal server would be required, but that introduces hardware or cloud costs.

By following these concrete steps—Google Forms, Google Sheets, a short Apps Script, and an optional free IFTTT applet—you can achieve full automation without any monetary outlay, while being aware of the trade‑off between immediacy and cost.

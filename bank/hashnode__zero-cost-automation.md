# Zero-cost automation

# Zero‑Cost Automation

I have built a zero‑cost automation workflow that moves data between services without paying a cent. The whole setup runs on free tiers of widely available tools, and I can share the exact steps I follow.

## Choose a trigger
The first step is to pick an event that happens automatically and is free to monitor. I use a Google Form to capture new sign‑ups. Every time a respondent submits the form, Google Forms creates a new row in a linked Google Sheet. This row addition is the trigger for the rest of the workflow.

## Create the automation script
I write a short Google Apps Script that runs whenever a new row appears. The script lives in the same spreadsheet and costs nothing.

```javascript
function onFormSubmit(e) {
  var email = e.values[2];          // column C holds the email address
  var name  = e.values[1];          // column B holds the name
  MailApp.sendEmail(email,
    "Welcome " + name,
    "Thanks for signing up! You are now on our list."
  );
}
```

The function is attached to the spreadsheet via **Extensions → Apps Script → Triggers → Add Trigger → onFormSubmit → From spreadsheet → On form submit**. The free quota of Google Apps Script (90 minutes per day) is more than enough for thousands of submissions each month.

## Add a second action
After sending the email, I want the new subscriber to appear in a Slack channel. I create an incoming webhook URL in Slack (free) and add a second line to the script:

```javascript
var slackUrl = "https://hooks.slack.com/services/XXXXX/XXXXX/XXXXX";
var payload = {
  text: ":handshake: New subscriber: " + name + " (" + email + ")"
};
UrlFetchApp.fetch(slackUrl, {
  method: "post",
  contentType: "application/json",
  payload: JSON.stringify(payload)
});
```

Both the email and Slack steps run in under a second each, well within the free execution limits.

## Optional: Chain multiple services
If you need to move data to another service, you can add more actions in the same script or create a separate script that reads the new row and calls additional APIs. For example, I have a second script that posts the same information to a free Twitter account via the Twitter API v2 (the free tier allows up to 500 tweets per month). The steps are identical: obtain a bearer token, make a POST request, and handle the response.

## Test the workflow
I always test with a dummy entry. I fill the form with my own email, watch the email arrive, check the Slack channel, and verify the row was added correctly. The whole process takes less than five minutes from start to finish.

## One honest limitation
The free Google Apps Script quota caps the total execution time at 90 minutes per day. If you anticipate more than a few hundred submissions per day, you will need to split the workload across multiple triggers or consider a self‑hosted solution such as n8n, which requires a server but still incurs no monetary cost. This trade‑off means you must monitor usage to avoid sudden failures.

## Summary of tools and steps
- **Trigger:** Google Form → Google Sheet (free)
- **Script engine:** Google Apps Script (free quota)
- **Email:** Gmail (free with a Google account)
- **Chat:** Slack incoming webhook (free)
- **Optional tweet:** Twitter API v2 free tier
- **Setup time:** ~5 minutes for a basic version
- **Monthly cost:** $0

By sticking to free tiers and a few lines of code, I keep the automation running without any subscription fees. The only constraint is the daily execution limit of the script engine, which I manage by

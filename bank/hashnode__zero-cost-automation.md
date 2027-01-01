# Zero-cost automation

# Zero-Cost Automation: Running an Online System on Free Tiers

I stopped paying for automation tools after my monthly bill hit $89 for a workflow that mostly moved data between two spreadsheets. I rebuilt the same system using only free tiers.

Here is the stack I use and the exact steps I followed.

## The tools

- **Google Sheets** as the database and input form
- **Google Apps Script** as the free serverless glue
- **Make.com** free tier for multi-step routing
- **Telegram** for instant notifications
- **GitHub Actions** for scheduled jobs that run without a computer being on

None of these require a credit card to start.

## The workflow

I run a lead-capture pipeline. A visitor fills out a form, the data lands in a Google Sheet, and the system routes it to the right person based on the value in a dropdown column.

### Step 1: Capture the data

I created a Google Sheet with columns for `timestamp`, `name`, `email`, `service`, and `status`. I attached a Google Form to the sheet so submissions arrive automatically.

### Step 2: Detect new rows with Apps Script

I opened the sheet, clicked Extensions > Apps Script, and pasted this code:

```javascript
function onFormSubmit(e) {
  var sheet = SpreadsheetApp.getActiveSheet();
  var row = sheet.getLastRow();
  var email = e.values[1];
  var service = e.values[3];
  
  var payload = {
    email: email,
    service: service,
    timestamp: e.values[0]
  };
  
  var options = {
    method: 'post',
    contentType: 'application/json',
    payload: JSON.stringify(payload)
  };
  
  UrlFetchApp.fetch('https://hook.make.com/your-webhook-url', options);
}
```

I set a trigger so `onFormSubmit` runs on every form submission. This costs nothing and handles up to 100 triggers per day on the free Google quota.

### Step 3: Route the data in Make.com

I created a scenario in Make.com with a custom webhook trigger. The webhook receives the JSON payload from Apps Script.

Next, I added a router with three paths:

1. If `service` equals "Design", send a Telegram message to the design lead.
2. If `service` equals "Writing", send a Telegram message to the writing lead.
3. For anything else, send a Telegram message to a general inbox channel.

Make.com’s free tier includes 1,000 operations per month. My pipeline uses about 120 operations monthly, so I stay well under the limit.

### Step 4: Notify instantly via Telegram

I created a Telegram bot with BotFather, grabbed the API token, and added the Telegram module to each router path in Make.com. The message includes the lead’s email and requested service. Notifications arrive within seconds.

### Step 5: Run scheduled maintenance for free

Once a week, I archive rows where `status` is "Done" and move them to a separate sheet called `Archive`. I wrote a second Apps Script function and set a time-driven trigger to run it every Monday. This keeps the main sheet under 5,000 rows, which helps it load quickly.

## What this saves me

Before the rebuild, I spent roughly five hours per week copying form responses into a notebook and emailing teammates manually. Now the same work happens in seconds. I process about 200 submissions per month without paying for a CRM, an automation platform, or a notification service.

## The honest limitation

Free tiers have silent ceilings. Make.com stops running scenarios once the monthly operation limit is reached, and Google Apps Script enforces daily quotas on triggers and URL fetches. If a service changes its

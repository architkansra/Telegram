# Zero-cost automation

# Zero-Cost Automation: My $0 Stack for Online Earning

I started automating my online earning system with exactly zero dollars in software costs. Not a trial. Not a "first month free." Zero recurring cost. The setup I describe below has run for months without me touching it, and it costs nothing to maintain.

Here is the exact stack, the specific workflow, and the one trade-off you need to accept.

## The Stack

I use four tools that have permanent free tiers:

1. **Google Forms** — intake and lead capture.
2. **Google Sheets** — database and logging.
3. **Google Apps Script** — the automation engine (free, runs on Google's servers).
4. **Cloudflare Workers** — optional webhook receiver for anything that needs to hit an external URL (100,000 requests/day free).

I do not use Zapier, Make, or any paid integration platform. Those charge per task. My system processes events at no per-run cost.

## The Workflow

The automation handles a simple earning loop: capture a lead, qualify it, notify me, and send a follow-up.

### Step 1: Build the intake form
I created a Google Form with three fields:
- Email address (short answer)
- Service interested in (dropdown: Writing, Design, Development)
- Monthly budget (short answer)

The form responses dump directly into a linked Google Sheet. Each row is a new lead.

### Step 2: Write the Apps Script
In the linked Sheet, I opened Extensions > Apps Script and replaced the default code with this:

```javascript
function onFormSubmit(e) {
  var email = e.values[1];
  var service = e.values[2];
  var budget = e.values[3];
  
  // Log to sheet
  var sheet = SpreadsheetApp.getActiveSheet();
  sheet.appendRow([new Date(), email, service, budget, "Pending"]);
  
  // Send internal alert
  GmailApp.sendEmail(
    "me@example.com",
    "New lead: " + service,
    "Email: " + email + "\nBudget: " + budget + "\nRow: " + sheet.getLastRow()
  );
  
  // Send client follow-up if budget is set
  if (budget && budget.length > 0) {
    GmailApp.sendEmail(
      email,
      "Thanks for your request",
      "Hi,\n\nI received your request for " + service + ".\n\nI will review your budget of " + budget + " and reply within 24 hours.\n\nBest"
    );
  }
}
```

### Step 3: Install the trigger
In the Apps Script editor, I clicked the clock icon (Triggers), added a new trigger, and set it to:
- Choose which function to run: `onFormSubmit`
- Select event source: `From spreadsheet`
- Select event type: `On form submit`

Now every form submission fires the script automatically.

### Step 4: Add external routing (optional)
If I need to push the lead to a third-party service that only accepts webhooks, I deploy a Cloudflare Worker that receives a POST request from Apps Script via `UrlFetchApp.fetch` and forwards it. The free tier handles 100,000 requests per day, which is more than enough for a solo operation.

## The Numbers

- **Monthly software cost:** $0.
- **Setup time:** About 45 minutes the first time.
- **Runs per day:** Unlimited for internal Google operations; GmailApp has a daily sending ceiling (roughly 100 emails for standard Gmail accounts, higher for Workspace).
- **Maintenance:** I check the sheet once a week. The script has not broken on its own.

## The Hon

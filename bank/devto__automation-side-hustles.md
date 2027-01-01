# Automation side hustles

# How I Build Small Automation Side Hustles Without Quitting My Day Job

I started my first automation side hustle with a $19 monthly Zapier plan and a messy Google Sheet. A local marketing agency was manually copying form submissions into a spreadsheet, then emailing each lead individually. I built a two-step automation that routed submissions to Airtable and triggered personalized Gmail drafts. They paid me $600 to build it.

That project taught me the pattern: find a task someone repeats at least five times a day, move it from human hands to a tool, and charge for the time you give back.

## The Workflow I Use

Every automation side hustle follows the same five steps for me.

**Step 1: Record the manual process.**  
I ask the client to record a five-minute Loom video showing exactly how they do the work now. I watch it and write down every click, copy-paste, and decision point. If a step requires human judgment—like deciding whether a lead is qualified—I note it as a branch point rather than trying to automate it away.

**Step 2: Map the tools.**  
I list the apps involved and check if they have APIs or native integrations. My default stack is:
- Make.com for complex multi-step workflows ($9/month for the core plan)
- Zapier for simple two-app connections ($29/month when I need it)
- Airtable as the database layer ($20/month per workspace)
- Google Sheets when the client already lives in spreadsheets
- Gmail or Slack for notifications

**Step 3: Build with dummy data.**  
I never connect a client’s live data on the first pass. I create test records in Airtable or Sheets, run the automation ten times, and watch for failures. A common failure point is a required field being blank, so I add filters that stop the workflow instead of sending broken data downstream.

**Step 4: Handoff with documentation.**  
I record a 15-minute walkthrough video showing how to turn the automation on and off, where to find error logs, and who to email if something breaks. I charge a flat setup fee plus a monthly maintenance retainer.

**Step 5: Price for outcomes, not hours.**  
For a simple lead-routing automation, I charge $400 to $800 upfront and $100 to $200 per month for maintenance. For a multi-app sync involving three or four tools, the setup fee starts at $1,500. I have found that small business owners pay more for “you never have to think about this again” than for “I built this in four hours.”

## A Real Example

One client ran a property management business. Every new tenant application arrived as a PDF attachment. They downloaded it, renamed it, uploaded it to Dropbox, and entered the tenant’s name and move-in date into a spreadsheet.

I built this flow:
1. Gmail watches for emails with “application” in the subject.
2. Make parses the PDF attachment and extracts the name and date using a simple text parser.
3. Make creates a row in Airtable.
4. Make uploads the PDF to a Dropbox folder named after the tenant.
5. Slack sends a message to the leasing agent.

Setup fee: $1,200. Monthly maintenance: $150. The client saved about six hours per week.

## Where to Find Work

I get most of my automation clients from three sources:
- Local business owners I already know who complain about “copying and pasting all day”
- Upwork clients searching for “Zapier expert” or “Make.com automation”
- Referrals from accountants and bookkeepers whose clients use messy spreadsheets

When I message a prospect, I

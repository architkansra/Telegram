# Automation side hustles

# Building a Repeatable Automation Side Hustle With Make and Airtable

The first automation I sold was a lead intake system for a local landscaping company. It took me eleven hours to build, and I charged six hundred dollars. The workflow watched their website contact form, pushed each submission into Airtable, sent a Gmail alert to the owner, posted a Slack message to their crew channel, and logged the row in a Google Sheet. The owner stopped manually copying form entries into a spreadsheet, and I had a template I could resell.

I now run this as a side hustle. I build small, bounded automations for service businesses, charge a setup fee plus a monthly maintenance retainer, and keep my day job. Here is how I do it, with the exact tools and numbers I use.

## The stack I actually use

- **Make.com** (formerly Integromat): the scenario builder where I connect apps and set logic. I prefer it over Zapier for multi-step workflows because the operations pricing scales better for high-volume automations.
- **Airtable**: the lightweight database that holds client records, leads, or inventory. Clients can edit it without breaking the automation.
- **Gmail**: for sending notifications and parsing incoming emails with filters.
- **Slack**: for real-time alerts to small teams.
- **Google Sheets**: as a dead-letter queue for failed automation runs and for simple client dashboards.

Total monthly tool cost for my own setup is under fifty dollars. Client costs vary, but most small businesses already pay for Gmail and Slack, so the only new expense is usually Make and Airtable.

## The service I sell

I do not sell "automation consulting." I sell one specific outcome: *stop doing this repetitive task manually.* Common examples I have built:

- New website form submission creates an Airtable lead, notifies the salesperson by email and Slack, and adds a row to a tracking sheet.
- Completed Stripe payment triggers a welcome email, adds the client to Airtable, and creates a Google Calendar onboarding event.
- New Google Review posted pulls the text and rating into Airtable and sends it to the client's marketing Slack channel.

Each build takes me between six and fifteen hours, depending on complexity. I charge a one-time setup fee of four hundred to twelve hundred dollars, plus a monthly maintenance fee of one hundred to two hundred dollars. The retainer covers monitoring failed runs, updating connections when a client changes a form field, and minor tweaks.

## My build process

Step one: find a boring, repeated digital task. The best candidates happen at least weekly, involve moving data between two or more apps, and do not require human judgment for every record. If a human has to read an email and decide what to do, that is not a good first automation.

Step two: document the manual version. I record my screen doing the task once, then write down every click, copy-paste, and decision point. This becomes the map for the Make scenario.

Step three: choose the trigger. Usually it is a new form submission, a new row in a spreadsheet, or an email with a specific subject line. I avoid triggers that depend on a human remembering to click a button.

Step four: build the scenario in Make. I start with one app module, test it, then add the next module. I never build a ten-step scenario all at once. If module four fails, I want to know whether modules one through three worked.

Step five: add error handling. Make has break and ignore directives for modules. I route failed runs to a Google Sheet so I can see what broke without digging through execution logs. Clients do not see errors; they see a clean system.

Step six: handoff and document. I record a five-minute Loom-style video showing the client how the automation works and where to find the data.

# Automation side hustles

# How I Run a Small Automation Side Hustle

I started selling small automations after I got tired of manually copying form submissions into my own invoicing spreadsheet. A friend asked if I could do the same for his business. I charged $300 for a setup that took me about two hours. That was the first side-hustle project, and the model has not changed much since then.

I sell bounded, repeatable automations rather than custom software. The most common requests I handle are routing web form leads into a CRM, syncing ecommerce orders to a fulfillment sheet, sending overdue invoice reminders, and cross-posting content from one platform to another. These are tasks that take a business owner ten minutes a day, but they hate doing them, and they add up over a month.

My stack stays deliberately simple. I use Make.com for visual workflows, Airtable as a lightweight database, Google Sheets for client-facing dashboards, and Gmail or Outlook connectors for email triggers. When a target website does not offer an API, I use Puppeteer to click through a login and scrape what I need. I try to avoid writing custom backend code because maintenance becomes my problem, not a one-time build.

Finding clients happens in three places. First, I watch local business Facebook groups and Reddit threads where someone complains about copying data between two tools. Second, I take one or two Upwork jobs to get a review, then move the client off-platform for repeat work. Third, I email solo consultants whose websites have a contact form but no obvious follow-up system. I do not run ads, and I do not cold-call.

Pricing is flat-fee per project. A simple two-step automation usually lands between $250 and $450. A multi-app workflow with conditional logic and error handling goes for $600 to $900. Ongoing maintenance is $75 per hour, billed in fifteen-minute increments. I do not charge hourly for the initial build because finishing faster would punish my income.

Here is how a typical project goes.

Step one: I ask the client to record a five-minute Loom video showing the manual process they want to replace. I watch it and list every app they touch, every field they copy, and every decision point where they choose what happens next.

Step two: I build a version on my own accounts using dummy data. If they use Typeform and Airtable, I create a test Typeform, a test Airtable base, and a Make scenario that watches for new submissions and creates a record. I add a Slack notification so they know it worked without checking Airtable.

Step three: I test edge cases. What happens if a required field is blank? What happens if the same person submits twice? What happens if their email provider delays the webhook? I fix those before the client sees anything.

Step four: I hand it over with a screen recording showing exactly where to click if something breaks, plus a written list of the apps and credentials involved. I include a fourteen-day window to fix bugs caused by my build, after which changes are billed at my maintenance rate.

One honest limitation: clients often underestimate how messy their own data is. I spend more time cleaning inconsistent spreadsheet columns, deduplicating contacts, and fixing broken email addresses than I do wiring the actual automation. A perfect workflow fails if the input is garbage, and the client usually assumes I will fix their source data as part of the automation fee.

If you want to start, pick one repetitive task you already do for yourself or a friend. Document it with screenshots. Build a free-tier version using Make or Zapier and Google Sheets. Show it to one person who hates that task. Charge for the second person.

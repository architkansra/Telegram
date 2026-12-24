# Automation side hustles

# I Sell Small Automations as a Side Hustle

I run a side business where I build small automations for solo founders and small teams. I do not build enterprise workflows. I fix one repetitive task at a time: moving form submissions into a spreadsheet, sending Slack alerts when a payment fails, or copying comments from social posts into a CRM.

My stack is boring on purpose. I use Make for visual workflows, Airtable as a lightweight database, and Gmail for triggers. When a client needs something Make cannot handle, I write a Python script and run it on a $5 DigitalOcean droplet. I keep the stack limited so I can support everything myself without hiring help.

Here is one example I repeat often. A client collects intake requests through a Typeform. They were manually copying each response into a Google Sheet, then emailing their team. I built a Make scenario that watches the Typeform, adds a row to the sheet, and sends a formatted Slack message to a channel. It takes about two hours to build and test. I charge $400 for the setup and $50 a month for monitoring. If the API breaks, I fix it.

I find clients through cold email and one freelance marketplace. My outreach is short: I name a specific task I saw them doing manually, link to a two-minute Loom video showing the automation, and propose a flat fee. Most of my revenue comes from three to five retainers at a time. That lands somewhere between $800 and $1,500 a month, depending on how many one-off builds I finish.

The honest limitation is maintenance. APIs change. A client renames a column in their spreadsheet and the scenario breaks. I spend roughly one hour a week fixing small breaks, and I bake that support into the monthly fee so I am not working for free when something stops moving.

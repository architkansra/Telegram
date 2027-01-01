# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

The first automation I sold was a Python script that pulled new form submissions from a client’s website, cleaned the data, and appended it to a Google Sheet. The client was paying a virtual assistant to do this by hand every morning. I charged $600 for the build and $80 a month to keep it running. It took me about six hours to write and test. That project taught me the core lesson of this side hustle: small businesses will pay to remove repetitive manual work, and they do not care how you do it as long as it works.

I split my automation work into three tiers. No-code workflows go through Make or Zapier. Data-heavy tasks live in Airtable with custom scripts. When a client needs something the visual builders cannot handle, I write a small Python script and run it on a $5-a-month virtual private server. I keep the stack boring so I can support it without becoming a full-time developer.

Here is a typical build I repeat often. A service business receives leads through a contact form, manually copies them into a CRM, and sends a follow-up email. I replace that chain with a webhook that triggers when the form submits. The payload goes into Airtable, creates a record, and fires a templated email through an SMTP service. If the lead does not reply in three days, a second automation sends a reminder. The whole thing runs in the background while the business owner focuses on calls instead of copy-pasting.

Pricing follows a simple pattern. I charge a flat build fee between $400 and $1,200 depending on complexity, plus a maintenance retainer of $50 to $150 per month. The retainer covers monitoring, minor edits, and fixing breaks when an API changes. Most of my clients pay for one build every two to three months. I aim for two active builds and three retainers at any time, which adds up to a few hundred dollars in recurring revenue on top of my day job.

Finding work does not require a marketing agency. I look for small businesses that advertise manual data entry, lead follow-up, or appointment scheduling. I send a short email that names the exact task I saw them doing manually and includes a two-minute Loom video showing how the automation would work. I do not pitch “digital transformation.” I pitch not copying and pasting rows anymore.

The honest trade-off is maintenance. Automations break when a third-party service changes its API, when a client adds a new field to a form, or when a spreadsheet column moves. I spend roughly one day every two weeks fixing broken workflows instead of building new ones. If you hate debugging someone else’s broken integration at midnight, this side hustle will frustrate you. If you can treat each break as a billable support ticket, it becomes a steady source of income.

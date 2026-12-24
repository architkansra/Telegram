# Automation side hustles

# I Sell Small Automations to Local Businesses for $300 to $800 Each

The first automation I sold was a $300 setup that moved Typeform submissions into Airtable and sent a customized Gmail confirmation to each lead. It took me four hours to build and two weeks to find the buyer. I now run a side hustle where I build these kinds of repeatable workflows for service businesses, and it brings in roughly $1,000 to $1,500 per month with about five hours of active work per week.

Here is how I do it, what I charge, and where it falls short.

## The Stack I Actually Use

I do not code custom software from scratch. I glue together tools my clients already pay for.

- **Make.com** (formerly Integromat) for the workflow logic
- **Airtable** as the lightweight database
- **Gmail** and **Google Sheets** for notifications and records
- **Stripe** or **PayPal** for payment triggers
- **Slack** for internal alerts

This stack is enough to handle 90 percent of the requests I get. The remaining 10 percent usually requires a short Python script, which I write and host on a $5-per-month virtual private server.

## A Typical Project: Client Onboarding

A common request is automating client onboarding for a freelancer or agency. The workflow looks like this:

1. A new client fills out a Typeform.
2. Make.com watches for that submission.
3. Make creates a record in Airtable with the client’s name, email, project type, and start date.
4. Make sends a Gmail welcome email using a template stored in Google Sheets.
5. Make creates a folder in Google Drive named after the client.
6. Make posts a message to a private Slack channel so the owner knows a new client arrived.

I charge $450 to build this exact flow. If the client wants ongoing maintenance—handling broken connections, updating email copy, or adding a new step—I charge $60 per month.

## How I Find Work

I do not use freelance marketplaces anymore. The race-to-the-bottom pricing there makes it impossible to charge for the actual value of the automation.

Instead, I look for businesses that already use several disconnected tools. A local bookkeeping firm using Gmail, Excel, and a PDF invoicing tool is a better target than a startup with a custom tech stack. I send a short email pointing out one specific manual task they do every week and offer to record a five-minute Loom video showing how it could run automatically.

When a client replies, I do a free 15-minute call, map the workflow on a whiteboard, and send a fixed-price quote. I take 50 percent upfront and 50 percent after delivery.

## Pricing and Numbers

- Simple one-step automation (form to spreadsheet): $150 to $250
- Multi-step onboarding or invoicing flow: $400 to $800
- Monthly maintenance retainer: $50 to $100
- Custom Python script for scraping or API work: $300 to $600 plus $30 per month hosting

At this rate, three projects per month covers my side-hustle goal. I keep a running list of workflow templates so I do not rebuild common patterns from scratch every time.

## The Honest Limitation

Automations break. A client changes a column name in Airtable, Google updates its API, or a payment webhook stops firing, and suddenly the workflow is silent. I am the on-call support person for every system I build. If a Saturday night failure stops a client’s lead intake, they expect a fix, not an explanation that it is the weekend

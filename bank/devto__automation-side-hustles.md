# Automation side hustles

# I Build $500 Automation Side Hustles for Service Businesses

The first automation I sold was a 20-minute Make scenario that copied form submissions into a Google Sheet and sent a Slack alert. I charged $400. The client had been doing it by hand every Monday morning for two years. They paid me because they wanted their Monday mornings back, not because they cared about webhooks or modules.

Here is how I run this side hustle, the exact stack I use, and the one trade-off that keeps it from being passive income.

## The Offer I Actually Sell

I do not sell "automation." I sell the removal of a repetitive task. The easiest pitch is to find a business that already does something manually twice a week and show them how it happens without them touching it.

The service I repeat most often is lead intake. A service business (pressure washing, landscaping, HVAC) gets inquiries through a website form or Facebook. Someone on their team copies the name, phone number, and address into a spreadsheet, then sends a follow-up text. I build the automation that does that copying and texting for them.

## My Standard Stack

I keep the toolset boring so clients can hand it off to another freelancer if they want.

- **Make** (formerly Integromat) for the workflow logic
- **Google Sheets** as the database
- **Gmail** or **Twilio** for notifications
- **Airtable** if the client needs a simple CRM view instead of a sheet

Total monthly tool cost for me: under $30. The client usually pays for their own Make and Twilio accounts.

## The Build Process

1. **Record the manual process.** I ask the client to show me exactly what they do when a new lead arrives. I write down every click, every copy-paste, and every decision point.
2. **Draw the scenario.** I map it in Make: trigger (new form response), action (add row to Google Sheet), action (send email or SMS), action (post to Slack channel).
3. **Build with dummy data.** I submit five fake leads through the client’s actual form to make sure the fields match. If the form asks for "Phone" but the sheet column is labeled "Mobile," the automation breaks.
4. **Add one safety check.** I include a filter so the scenario only runs if the email address is not empty. This prevents blank rows from cluttering the sheet.
5. **Handoff.** I record a 10-minute Loom video showing how to turn it on, how to turn it off, and where the data lands. I do not leave the client dependent on me for daily operations.

## Pricing and Math

- **Setup fee:** $300 to $800, depending on how many apps are connected
- **Optional maintenance:** $100 per month for monitoring and minor fixes

A typical lead-intake automation takes me three to six hours to build and test. At $500, that is roughly $83 to $166 per hour. The client saves about five hours per week of manual data entry. At their internal labor rate, the automation pays for itself in the first month.

I do not charge by the hour. I charge by the outcome. If I can build it in two hours because I have done the same scenario three times before, I still charge $500.

## How I Find Clients

I look for businesses that are big enough to have a website form but small enough that the owner still does admin work. I search local directories, read reviews, and look for complaints about slow response times. Then I send a short email:

> I noticed your contact form goes to an inbox. I built an automation that logs new submissions into a spreadsheet and texts you immediately so you never

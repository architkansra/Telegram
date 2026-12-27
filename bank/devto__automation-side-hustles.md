# Automation side hustles

# How I Built a Recurring Revenue Side Hustle Selling Simple Automations

I build simple automations for small business owners and charge a flat setup fee plus a monthly retainer. No custom software, no venture funding, just connecting tools they already pay for so they stop doing manual data entry.

## The specific automation I sell most

The most common request I get is lead intake. A business runs ads or has a contact form, and someone manually copies each submission into a spreadsheet, then sends a text message, then adds a task to their calendar. It takes them fifteen minutes per lead. At twenty leads a week, that is five hours of administrative work.

I replace that with a four-step workflow:

1. A form submission arrives (Typeform, Tally, or Google Forms).
2. Make watches for the new submission and checks a Google Sheet to see if the email already exists.
3. If it is new, Make sends an SMS through Twilio and creates a row in the sheet.
4. Make sends a Slack message to the owner so they know to follow up.

Total build time: about five hours once you have done it a few times.

## The stack I actually use

I do not invent new tools. I use:

- **Make** as the automation platform (scenario builder, not code)
- **Google Sheets** as the lightweight database
- **Twilio** for SMS notifications
- **Gmail** or **Outlook** for email triggers
- **Slack** for internal alerts
- **Loom** for client handoff videos

Monthly tool costs for a typical client setup run around $35 to $60, depending on SMS volume. I bill that separately or bake it into the retainer.

## Pricing and numbers

For a standard lead-intake automation like the one above, I charge:

- **Setup fee:** $450
- **Monthly retainer:** $60 (covers monitoring, minor fixes, and one change request per month)

At five clients, that is $2,250 upfront and $300 recurring. My time cost per build drops after the first two because I duplicate the scenario and swap credentials. The honest limitation is that maintenance owns my weekends. If a client changes their form fields or Twilio updates an API, the automation breaks and I am the one who gets the alert. I cap my client list at six active automations so I am not doing support instead of building.

## How I find work without a portfolio site

I do not run ads. I search local business directories for companies with contact forms but no obvious CRM, then send a short email:

- Subject: Your contact form
- Body: I noticed you receive inquiries through your website. I built an automation that logs those submissions into a spreadsheet and texts you immediately, so nothing sits overnight. I can show you a 3-minute video of how it works.

I attach a Loom screen recording of a dummy scenario running with fake data. Specificity wins: I mention their industry, I name the tools I would connect, and I quote a price in the first email. Most replies come from owner-operated businesses with five to twenty employees.

## A sample build from start to finish

Here is the exact sequence I follow for a new client:

1. **Discovery call (30 minutes):** I ask them to show me their most hated repetitive task. If it happens in a browser and involves copying information between two places, it is a candidate.
2. **Process map:** I draw the steps in a notebook. Trigger, condition, action, notification. If I cannot explain it in three sentences, it is too complex for a fixed-price side-hustle build.
3. **Build in Make:** I connect the accounts, map the data fields, and add a filter so duplicate submissions do not create duplicate rows.
4. **Test with

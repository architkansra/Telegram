# Automation side hustles

# I Sell Small Automations to Local Businesses

The first automation I sold was a script that copied new leads from a website contact form into a Google Sheet and sent the business owner a text message. I charged $350. It took me about four hours to build, including the back-and-forth with the client. That was the moment I stopped treating automation as a hobby and started treating it as a service.

Here is how I run this side hustle, what I charge, and where it breaks down.

## What I Actually Sell

I do not sell "automation" as a vague concept. Most small business owners do not know what that means, and they do not want to buy it. I sell one outcome: **stop copying and pasting data between two tools.**

Common builds I deliver:
- New form submissions added to a CRM and logged in a spreadsheet
- Invoices parsed from email and entered into accounting software
- Inventory low-stock alerts sent to Slack or SMS
- Appointment reminders pulled from a calendar and texted to clients

If a task is repetitive, digital, and happens at least once a week, it is a candidate.

## My Stack

I keep the toolbox small so I am not learning a new platform for every client.

- **Make** (formerly Integromat): My main workhorse for multi-step workflows between apps that do not have native integrations.
- **Google Apps Script:** For free, lightweight automations inside Google Workspace.
- **Python with BeautifulSoup and Selenium:** When I need to scrape a website that has no API.
- **Airtable:** As a lightweight database when a client outgrows spreadsheets.
- **Twilio:** For SMS notifications.
- **Zapier:** Only for very simple two-app connections where the client wants to manage it themselves afterward.

I do not build custom web applications. I connect things that already exist.

## How I Find Clients

I do not rely on freelance marketplaces anymore. The competition drives rates down, and clients there often want a full-time developer for fixed-price gigs.

Instead, I look in local business groups and community forums. I search for phrases like "manually entering," "copy and paste," and "tired of typing." When I find a post where someone complains about repetitive data entry, I reply with a specific observation, not a pitch.

Example: "It looks like you are copying new customer info from your intake form into QuickBooks by hand. I can build a connection that does that automatically."

I offer a free 15-minute audit. On the call, I ask them to show me their screen while they do the task. I watch for the exact buttons they click and where the data goes. If I can build it in under a day, I quote a flat project fee plus a small monthly maintenance fee.

My typical numbers:
- Outreach: 20 messages per week
- Calls booked: 2 to 3
- Projects closed: 1 per week
- Project fee: $300 to $800
- Maintenance: $50 to $150 per month

## A Real Build Example

A boutique gym owner was manually transferring new member sign-ups from Typeform to Mailchimp, then texting each person a welcome message. She spent about five hours a week on it.

Here is the workflow I built:

1. Typeform submission triggers a webhook in Make.
2. Make creates a record in Airtable with the member's name, phone, and membership tier.
3. Make adds the email to a Mailchimp audience.
4. Make sends an SMS through Twilio with the gym address and first-class instructions.
5. Make emails the owner a daily summary of new sign-ups.

Total build time: 6 hours.
Project fee: $500.
Monthly maintenance

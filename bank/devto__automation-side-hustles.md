# Automation side hustles

# I Sell Small Automations as a Side Hustle

The first automation I sold took six hours to build and earned $450. It moved new Typeform submissions into a Google Sheet, then sent a Slack alert to the client's sales channel. The client had been copying and pasting lead data by hand every morning. I showed them a two-minute Loom of the manual process, then a two-minute video of it running without them. They paid the invoice before I sent the handoff document.

I now run four to six of these small automations at a time. None of them require venture capital, a personal brand, or a software product. They are point-in-time fixes for repetitive digital labor, and they scale because the same logic works for different clients in the same industry.

## Where I find ideas

I look for three signals:

1. A task happens at least three times per week.
2. The task involves moving information between two apps that do not talk to each other.
3. The person doing the task complains about it out loud.

Common sources: real estate agents copying leads from Facebook forms into a CRM, e-commerce owners manually sending tracking numbers, consultants copying meeting notes from Notion into invoices. I do not build custom platforms. I bridge existing tools.

## The stack I actually use

I keep the toolbox small so I do not spend more time learning software than building automations.

- **Make** (formerly Integromat) for visual workflows. It handles complex logic better than Zapier and costs less at higher operation volumes.
- **Python** with `requests` and `BeautifulSoup` for scraping when an app has no API and no native integration.
- **Airtable** as a lightweight database when the client needs a viewable record of automation output.
- **Gmail API** and **SendGrid** for transactional emails that must look like they came from a person.
- **Loom** for client demos. A three-minute video sells better than a ten-page proposal.

## Three repeatable offers

I do not invent new services for every client. I sell the same three automations with minor adjustments.

### Lead intake pipeline
Trigger: New submission in Typeform or Google Forms.  
Action: Create record in Airtable. Send Gmail welcome email to the lead. Post message to a Slack channel. Tag the record with the submission date.

Setup time: 5 hours.  
Flat fee: $500.  
Monthly maintenance: $75.

### Invoice follow-up
Trigger: New row added to a Google Sheet with an invoice due date.  
Action: Check

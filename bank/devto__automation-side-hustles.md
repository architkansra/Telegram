# Automation side hustles

# Selling Small Automations as a Side Hustle

I sell small automations to small businesses. Not enterprise AI platforms or complex RPA suites. Just scripts and no-code flows that move data from one place to another so a person doesn’t have to copy-paste it manually. Over the last few years, this side hustle has consistently brought in between $800 and $1,500 per month with roughly five to eight active clients at any time.

Here is how I do it, what I charge, and where it breaks down.

## What I actually sell

Most of my revenue comes from four repeatable automation types:

1. **Lead capture.** A service business gets inquiries through a website contact form, Facebook, and Instagram. Instead of someone typing each lead into a spreadsheet or CRM, I route them all into one Google Sheet or Airtable base with a Slack or email notification.
2. **Invoice and receipt parsing.** A freelancer or e-commerce seller downloads PDF invoices from a vendor portal, then manually enters line items into QuickBooks or Xero. I build a script that watches an inbox folder, extracts the relevant fields, and creates a CSV ready for import.
3. **Price and stock monitoring.** A small reseller checks competitor websites daily to see if prices changed or an item came back in stock. I run a scheduled scraper that sends an alert when a threshold is hit.
4. **Cross-posting.** A content creator publishes to one platform and wants the same caption and media posted to three others without logging into each account separately.

None of these require custom machine learning or a mobile app. They are boring, repetitive, and valuable because they save a business owner two to five hours every week.

## The stack I use

I keep the toolbox small so I am not maintaining ten different frameworks:

- **Python** for scraping and data transformation (BeautifulSoup, Playwright, pandas).
- **Google Sheets API** and **Airtable API** as lightweight databases that clients can still edit manually.
- **Gmail SMTP** and **SendGrid** for notifications.
- **Make.com** or **Zapier** when the client needs something they can tweak themselves without touching code.
- A **$5–$10 monthly VPS** or PythonAnywhere to run scheduled scripts.

If a task can be done in Zapier in under an hour, I build it in Zapier. If it needs conditional logic, API authentication, or runs more than a few times a day, I write a Python script.

## How I find clients

I do not run ads. My pipeline comes from three sources:

- **Local outreach.** I email or visit small businesses in my city—real estate offices, cleaning companies, auto detailers—and ask what they do every Monday morning that feels like waste. I offer a free 15-minute audit.
- **Niche forums and Facebook groups.** I search for people complaining about manual data entry in groups for Etsy sellers, Shopify store owners, or freelance bookkeepers. I reply with a specific observation, not a generic pitch.
- **Referrals.** One happy client usually knows another business owner with the same spreadsheet problem.

My first client came from a local Chamber of Commerce directory. I sent ten emails and got one reply. That one client paid $250 for a lead-capture setup and then signed up for $40/month maintenance.

## Pricing and packaging

I charge in two parts:

- **Setup fee:** $200–$600 depending on complexity. This covers building, testing, and documenting the automation.
- **Maintenance fee:** $30–$80 per month. This covers monitoring, fixing breaks when a website changes its layout, and minor tweaks.

I do not charge hourly for the build. If a script takes me four hours or fourteen

# Automation side hustles

# How I Run Automation Side Hustles Without Trading Hours for Dollars

I built my first paid automation because I was tired of manually copying form submissions into a spreadsheet. A client paid me $450 to connect their website contact form to a Google Sheet, send a Slack alert, and fire off a confirmation email. That single workflow took me about six hours to build and test. It still runs without me touching it.

Since then, I have run a small portfolio of automation side hustles. I do not build apps. I connect tools that already exist so small businesses stop doing repetitive manual work.

## What I actually automate

Most of my revenue comes from three repeatable patterns:

**Lead intake and routing**
A prospect fills out a Typeform or Tally. The automation creates a record in Airtable, assigns a lead owner based on territory, sends a Slack message to the sales channel, and emails the prospect a Calendly link. I charge between $500 and $900 to build it, plus a monthly retainer of $75 to $150 to keep it running.

**Ecommerce order sync**
Orders from Shopify or WooCommerce get pushed into a Google Sheet, then into a simple accounting tool. The automation flags low inventory and sends a Slack message when a high-value order comes in. Setup fees here run from $800 to $1,200.

**Content repurposing**
An RSS feed or Notion database triggers a Make scenario that formats the text, shortens the link, and drafts posts for LinkedIn and X. The client reviews the drafts in a Google Doc before anything publishes. I charge $600 to $1,000 for the build and $100 per month for monitoring.

## The stack I use

I do not chase new tools. I stick to a small set of platforms that have stable APIs and good error logging.

- **Make.com** for the bulk of multi-step workflows. It handles branching logic and API connections better than Zapier for complex scenarios, and the operations pricing scales predictably.
- **Zapier** only for simple two-step triggers when a client already has an account and wants to maintain it themselves.
- **Airtable** as a lightweight database when the client needs a visual interface they can edit without breaking the automation.
- **Google Sheets** when the client already lives in spreadsheets and just wants rows added automatically.
- **Gmail API** and **Slack API** for notifications and outreach.
- **Puppeteer** or **Playwright** for the occasional scrape when no official integration exists. I keep these scripts minimal because they break the most often.

## A sample workflow, step by step

Here is one automation I maintain for a consulting client:

1. A new row appears in a Google Sheet labeled "New Leads."
2. Make checks if an email address already exists in Airtable to prevent duplicates.
3. If it is new, Make creates a contact in Airtable and assigns a status of "New."
4. The automation sends a templated but personalized email through the Gmail API.
5. It posts a message to a private Slack channel with the lead name, source, and a link to the Airtable record.
6. It updates the Google Sheet row with the status "Contacted" and a timestamp.

The whole thing runs in under ten seconds. The client used to do this by hand for twenty minutes every morning.

## Real numbers

I currently manage twelve active automations across six clients. Monthly retainers range from $75 to $400 per client, depending on how many operations run and how much monitoring I provide. Setup fees range from $400 to $1,200. I spend roughly eight hours a week on maintenance and new builds. One of my longest-running clients has not

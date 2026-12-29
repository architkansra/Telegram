# Automation side hustles

# How I Run Automation Side Hustles Without Trading All My Time

I started charging $75 per automation because I was tired of manually copying data between Google Sheets and client CRMs. The first script took me three hours to write and debug. I billed it as a flat project fee. That was the moment I stopped selling hours and started selling outcomes.

Here is how I built and operate a small automation side hustle, the exact tools I use, and the trade-off I accept every month.

## The Stack I Actually Use

I keep the toolbox small. More tools mean more things to break.

- **Make** (formerly Integromat): The glue for most multi-step workflows. I use it when I need visual logic and error handling without writing a server.
- **Google Apps Script**: Free, lives inside Google Workspace, and ideal for sheet-based automation.
- **Airtable**: Acts as a lightweight database and CRM for clients who outgrew spreadsheets.
- **Python with BeautifulSoup and Selenium**: For scraping public data and filling web forms when no API exists.
- **Zapier**: Reserved for simple, one-off client requests where speed matters more than cost.

## A Real Workflow I Ship Repeatedly

One of my most common projects is lead intake for service businesses. The client wants form submissions to flow into their CRM, trigger a welcome email, and create an invoice draft without anyone touching a keyboard.

The steps look like this:

1. Client publishes a form on their website.
2. Form submission hits a Make webhook.
3. Make creates a record in Airtable with the lead details.
4. Make sends a Slack message to the client’s sales channel.
5. Make adds a row to a Google Sheet used for weekly reporting.
6. A Google Apps Script generates a draft invoice in QuickBooks Online based on the Airtable record.

I charge between $300 and $900 for this setup, depending on how many apps are involved and how much data cleaning is required. Maintenance runs $150 to $250 per month if the client wants me to monitor it and fix breakages.

## How I Find Work Without a Portfolio Site

I do not run ads or maintain a personal brand. My flow is direct and repeatable.

- **Upwork**: I search for “Zapier,” “Make,” “Google Apps Script,” and “web scraping.” I respond only to jobs with clear requirements and a fixed budget. A generic cover letter gets ignored. I mention one specific detail from their post and propose a concrete next step.
- **Local outreach**: I email small businesses in one niche—property management, e-commerce, or independent insurance agents—and attach a two-minute Loom video showing a manual task I spotted on their website and how I would automate it.
- **Referrals**: Once a client is happy, I ask for one introduction to another business owner in their network.

I cap side-hustle work at ten hours per week so it never competes with my primary income.

## Pricing and Numbers That Hold Up

- Flat project fee: $250 to $1,200 based on complexity.
- Hourly troubleshooting: $100 per hour, billed in 30-minute increments.
- Monthly maintenance: $150 to $300 per automation, depending on volume.
- Average monthly side income: $1,200 to $3,000 after expenses.

These numbers are not promises. They are what my actual invoices have looked like across different clients and niches.

## The Honest Limitation

Automation side hustles break. APIs change, websites update their markup, and clients grant then revoke access at inconvenient times. Because this is side work, I cannot offer 24/7 support. I set expectations upfront: I

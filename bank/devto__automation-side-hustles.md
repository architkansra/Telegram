# Automation side hustles

# I Automate Repetitive Tasks for Small Businesses: My Side Hustle Setup

The first automation I sold was a workflow that captured new leads from a Typeform, added them to an Airtable base, and posted a message to a Slack channel. I charged $300 for the build and $50 monthly for upkeep. That single client paid for my Make.com subscription for the year, and it showed me that small businesses will pay to remove manual work they hate doing.

I run this side hustle on nights and weekends. Here is how I structure it, what I charge, and where it breaks down.

## Find the Right Task to Automate

I look for tasks that meet three criteria: they happen at least weekly, they move data between two apps, and they follow a fixed set of rules. Good examples include:

- Copying invoice details from emails into a spreadsheet
- Moving new website form submissions into a CRM
- Posting the same content across three social platforms
- Matching purchase orders to shipping notifications

If a human is doing copy-paste work for more than five hours a month, it is usually worth automating.

## My Stack

I keep the toolset small so I do not spend more time managing software than building solutions.

- **Make.com** for visual workflows and multi-step logic
- **Zapier** for simple two-app connections when speed matters more than cost
- **Airtable** as a lightweight database when the client does not have one
- **Python** with `pandas` and `openpyxl` for anything that requires data cleaning or Excel manipulation
- **Gmail API** and **Google Sheets API** for custom scripts when no pre-built integration exists

I rarely start with code. I build the first version in Make or Zapier so the client can see the logic without me writing a single line of Python. If the workflow needs custom calculations or file parsing, I rewrite it in Python and host it on a $5-per-month virtual private server.

## A Concrete Example

One client ran a property management business. Every Monday, their assistant downloaded a CSV of maintenance requests from one portal, reformatted it in Excel, and uploaded it to their accounting software. It took about four hours each week.

I built a Make scenario that:

1. Watched a specific folder in Dropbox for new CSVs
2. Parsed each row and validated required fields
3. Sent valid rows to the accounting software via API
4. Logged errors to a Google Sheet so the assistant could fix bad data manually

Setup took me about 12 hours across two weekends. I charged $1,800 for the build and $200 monthly for monitoring and fixes. The client saves roughly 16 hours of labor per month, and I net about $150 after server costs.

## Pricing Model

I use a two-part pricing structure for every project:

- **Build fee:** A flat rate based on estimated hours, usually between $500 and $3,000 depending on complexity
- **Maintenance fee:** A monthly retainer, typically 10 to 15 percent of the build fee, covering API errors, app updates, and minor changes

This separates the upfront work from the ongoing responsibility. Without the retainer, I would be doing free support every time a vendor changes its API response format.

## How I Get Clients

I do not run ads. I find work through three channels:

1. **Local business groups:** I attend one meetup per month and ask people what task they do every week that feels like a waste of time.
2. **Referrals:** After finishing a project, I ask the client for one introduction to another business owner in their industry.
3. **LinkedIn posts:** I write short breakdowns of specific problems I solved, such as

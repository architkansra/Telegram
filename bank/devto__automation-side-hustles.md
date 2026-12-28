# Automation side hustles

# Automation Side Hustles: A Practitioner's Playbook

I built my first paid automation because a friend ran a small e-commerce shop and spent every Monday copying order details from Gmail into a Google Sheet. It took her about three hours. I wrote a Python script that parsed the emails, pulled the order numbers and totals, and appended them to the sheet in under a minute. She paid me $350. That was the moment I realized people will pay to remove repetitive manual work from their week, even if the saving is only a few hours.

Since then, I have run several small automation side hustles while keeping a full-time job. None of them required venture capital, a fancy office, or a large team. They required one thing: finding a task someone does by hand, building a reliable way to do it without hands, and charging for the time saved.

## The stack I actually use

I do not chase new frameworks. I use tools that are boring, stable, and easy to hand off if a client ever wants to take over.

- **Python 3** with `pandas`, `BeautifulSoup`, and `Playwright` for web scraping and data transformation.
- **Google Apps Script** for lightweight automations inside Google Workspace.
- **Make.com** or **Zapier** when the client needs a visual workflow they can tweak themselves.
- **Airtable** as a lightweight database when a spreadsheet is not enough but a SQL database is overkill.
- **AWS Lambda** or a $5-per-month VPS for scripts that need to run on a schedule without my laptop being open.
- **Stripe** for invoicing and one-time or recurring payments.

The total monthly infrastructure cost for most of my side-hustle automations is under $20, and many run on free tiers.

## Three repeatable patterns

I keep coming back to the same three automation templates because they solve common problems across industries.

### 1. Lead enrichment and CRM entry
A service business receives inquiries through a website contact form. Someone manually copies the name, email, and project details into a CRM or spreadsheet. I built a workflow that watches the form submissions, enriches the lead with public company data, creates a record in Airtable, and sends a Slack notification to the owner. I charge between $400 and $700 for setup, plus $50 to $100 per month for monitoring.

### 2. Invoice reconciliation
A freelancer or small agency downloads PDF invoices from a portal, opens each one, and types the amounts into accounting software. I wrote a script that watches a specific folder or email inbox, extracts line items from the PDFs, and exports a CSV ready for import into QuickBooks or Xero. Setup is typically $500 to $900 depending on how many invoice formats need support.

### 3. Content cross-posting
A creator publishes long-form articles and wants them shared across multiple platforms with platform-specific formatting. I built a pipeline that takes an RSS feed, rewrites the headline and summary for each destination using templates, and posts via API. I charge $300 to $600 for the initial build and $75 per month to keep the connections alive.

## Pricing and scoping

I price by project, not by hour, because the client is buying an outcome, not my typing speed. A small automation that saves five hours per week usually lands between $300 and $800. I add a monthly maintenance fee of 10 to 15 percent of the build price if the automation touches external websites or APIs that change without notice.

Before I write code, I ask for a screen recording of the person doing the task manually. I time it. If it takes less than 30 minutes per week, it is probably not worth automating

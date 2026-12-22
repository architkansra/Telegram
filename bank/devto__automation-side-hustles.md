# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I built my first automation side hustle because I was tired of copying data from one spreadsheet to another by hand. A local retail client paid me $300 to stop doing it manually, and I realized the value was not in the code itself but in removing a repetitive task from someone's weekly routine.

Since then, I have run three different automation side hustles at the same time. None of them require full-time hours, and none of them depend on being an expert software engineer. The core pattern is always the same: find a manual workflow that a business already pays someone to perform, build a system that does it faster, and charge for the result.

## The services I actually sell

I stick to three categories because they have clear boundaries and easy-to-prove value.

**Price monitoring reports.** I write scripts that check public product pages for price changes on a set schedule. When a competitor drops a price, the system sends an email alert with a screenshot and a link. I charge a one-time setup fee of $250 to $500 per store, plus $40 to $80 per month for monitoring and delivery. Most clients want five to twenty products tracked.

**Lead list enrichment.** A client gives me a list of website URLs. My automation visits each page, pulls contact information and social profiles, cleans the data, and exports it to a spreadsheet or CRM. I charge $0.50 to $1.50 per record, with a minimum order of 500 records. A typical job takes me two to four hours of setup and earns $400 to $800.

**Invoice and receipt reconciliation.** I connect a client's payment processor to their accounting spreadsheet. When a new payment arrives, the system logs the amount, matches it to an invoice number, and flags anything that does not reconcile. I charge $200 setup and $60 per month per integration.

## My stack

I use tools that are stable and well-documented so I do not spend my weekends rewriting everything.

- **Python** for scraping and data transformation. I use Playwright for sites that require JavaScript and BeautifulSoup for static HTML.
- **Make** (formerly Integromat) for scheduling and connecting apps without writing glue code for every single step.
- **Airtable** or **Google Sheets** as the database and client-facing dashboard.
- **Stripe** for invoicing and recurring payments.
- **Gmail API** or **SendGrid** for sending alerts and reports.
- **GitHub Actions** for running simple Python scripts on a timer without managing a server.

I do not build custom dashboards unless the client pays extra. A spreadsheet with filters is usually enough.

## A typical project, step by step

Here is how I handle a price-monitoring engagement from first contact to delivery.

**Step 1: Scope the manual task.** I ask the client to show me exactly what they do now. If they spend two hours every Monday copying prices into a sheet, that is my baseline. I note the websites involved, how many pages, and whether the data is behind a login.

**Step 2: Write a scraper for one page.** Before I build anything else, I extract data from a single product page and save it to CSV. If the site blocks simple requests, I switch to Playwright. I test the script at least three times to make sure it is not breaking on minor layout differences.

**Step 3: Set up the schedule.** I put the script on GitHub Actions or a small server so it runs automatically. I configure Make to watch the output, format an email, and send it to the client. I also write the results to Airtable so the client can see history.

**Step 4: Deliver the output, not the

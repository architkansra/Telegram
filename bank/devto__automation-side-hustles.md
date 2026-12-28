# Automation side hustles

# How I Run an Automation Side Hustle Without Quitting My Job

I build small automations for businesses that do not have an engineering team. My side hustle is not a course, not an agency, and not a software product. It is me, a laptop, and a handful of connectors between tools my clients already pay for.

I charge between $400 and $900 per automation, plus a monthly maintenance fee of $150 to $300. Most of my clients are service businesses: landscaping companies, accounting firms, and e-commerce shops. They all have the same problem. Someone manually copies data from one place to another every morning.

Here is how I do it.

## The Stack

I use Make as the central hub because it handles complex logic and error handling better than Zapier for the price. I pair it with Airtable or Google Sheets as the database, Gmail or Outlook for email, and Typeform or Google Forms for intake. For PDFs, I use PDF.co. When a task is too weird for no-code, I write a small Python script using BeautifulSoup or Selenium and run it on a $5 DigitalOcean droplet.

## A Typical Build

One client ran a property management business. Every time a new lease was signed, their assistant copied the tenant's name, move-in date, and rent amount from a Typeform into a Google Sheet, then sent a welcome email and created a folder in Google Drive.

I replaced that with this flow:

1. Typeform submission triggers a Make scenario.
2. Make looks up the property address in Airtable to assign the correct manager.
3. Make creates a row in Google Sheets.
4. Make sends a templated Gmail to the tenant with the lease PDF attached.
5. Make creates a folder in Google Drive named after the tenant.
6. Make posts a Slack message to the client's operations channel.

I built it in about eight hours. The client now saves roughly five hours per week, and I charge a $220 monthly retainer to keep it running.

## How I Find Work

I do not bid on generic freelance marketplaces. I search for local businesses with job postings for "administrative assistant" or "data entry clerk." Those postings tell me exactly where the manual pain is. I send a short email pointing out one specific repetitive task on their website or in their public process, and I offer to record a free Loom video showing how it could be automated.

If they reply, I charge a flat discovery fee of $100 to map the workflow and write a fixed-price proposal. Most projects close between $600 and $1,200 total.

## The Honest Limitation

Automations break. A client changes a column name in their spreadsheet, a form provider updates its API, or an email template gets flagged as spam. I spend about twenty percent of my side-hustle hours fixing existing workflows instead of building new ones. I price my retainers to cover that maintenance, but it means the income is not fully passive.

If you want to start, pick one repetitive task you can document in a ten-minute video, build it in Make with dummy data, and show it to a business that does that task manually. Specifics sell better than promises.

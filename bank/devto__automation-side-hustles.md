# Automation side hustles

# How I Built a Side Hustle Selling Small Automations

I started selling automations after I built a script that copied leads from a web form into a Google Sheet and sent me a text message. It took me about four hours to build. I charged $300 for it. That was the first time I realized people will pay to remove repetitive work from their day, even when the fix is small.

Here is how I run this side hustle, what I charge, and the tools I actually use.

## The services I sell

I do not build enterprise workflows. I sell small, specific automations that save a business owner five to ten hours a week. The ones I repeat most often are:

- **Lead intake:** Typeform or Gravity Forms submission creates a row in Airtable, pings a Slack channel, and drafts a Gmail reply using a template.
- **Invoice collection:** Gmail parses PDF attachments, extracts totals with a simple parser, appends them to a Google Sheet, and flags anything overdue.
- **Price monitoring:** A Python script checks a list of product pages once a day and emails me when a price drops by more than a set percentage.
- **Content cross-posting:** An RSS feed triggers posts to Twitter and LinkedIn through Make, with a delay between platforms so they do not look identical.

I charge flat fees for builds and a smaller monthly retainer for maintenance. A standard build ranges from $250 to $800 depending on how many apps are involved. Maintenance is usually $75 to $150 per month per automation. One client has paid me $150 every month for eighteen months to keep a lead-routing scenario running.

## My stack

I keep the tool list short. Most client work happens in these four places:

- **Make.com** (formerly Integromat): The core of almost everything I sell. It connects apps without code and handles error routing better than Zapier for multi-step logic.
- **Zapier:** Only when a client already pays for it and refuses to switch. It is easier to explain to non-technical owners, but more expensive at scale.
- **Airtable:** Acts as the database for lead trackers, inventory logs, and client dashboards.
- **Python with BeautifulSoup and Selenium:** For anything that requires scraping a website that does not have a public API.

I host small Python scripts on Pipedream or a $5 DigitalOcean droplet. I do not manage servers for clients unless they ask for it.

## How I find work

I do not bid on generic "automation expert" postings on Upwork. Those are flooded. Instead, I look for businesses doing visible manual work and send a short Loom video showing their current process and a 60-second version of what the automation would do.

My outreach formula:

1. Find a local business with a public website that accepts form submissions or publishes pricing pages.
2. Record myself doing the manual task once—copying form entries into a spreadsheet, checking competitor prices, downloading reports.
3. Build a working prototype in Make’s free tier using dummy data.
4. Send the Loom video with a subject line like "Your form submissions are going to a spreadsheet by hand."
5. Offer a 30-day fix-if-it-breaks guarantee. If the integration breaks in the first month, I repair it at no charge.

Most of my clients come from local Facebook groups and cold emails to service businesses—lawn care, cleaning, accounting, and e-commerce shops.

## A sample build from start to finish

A recent client ran a small property-management company. Every time a new lease was signed, someone manually typed the tenant’s name, move-in date, and rent amount into three different spreadsheets and emailed the welcome packet.

I built this:

1. **Trigger:** Doc

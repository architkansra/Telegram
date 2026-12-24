# Automation side hustles

# How I Run an Automation Side Hustle Without Quitting My Day Job

I sell small automations to local businesses. Not AI agents. Not complex enterprise workflows. Just simple bots that move data between tools so a human doesn't have to copy-paste it.

My most repeatable offer is lead enrichment. A client gives me a list of 500 business names in a Google Sheet. I return the same sheet with websites, phone numbers, owner names, and decision-maker emails filled in. I charge $800 per batch.

Here is the exact stack I use:

- **Apify** for scraping Google Maps and website contact pages
- **Airtable** as the lightweight database and client dashboard
- **Make** to connect Apify to Airtable and trigger the enrichment
- **Gmail** to send the final file to the client
- **Stripe** for invoicing

The workflow looks like this:

1. Client uploads a CSV of business names to a shared Airtable base.
2. Make watches that table for new records.
3. When a new record appears, Make sends the business name to an Apify actor that scrapes Google Maps for the website and phone number.
4. Make takes the website URL and runs it through a second Apify actor that looks for contact and about pages.
5. Any email addresses found get pushed back into Airtable.
6. I review the rows, export to CSV, and email it to the client.

Total hands-on time per batch is about 45 minutes. Most of that is spot-checking the data before delivery.

Pricing is flat per project, not hourly. A simple sheet enrichment runs $600 to $1,000 depending on row count. A recurring sync between a client's website form and their accounting software runs $1,200 upfront plus $150 per month for maintenance. My tooling costs stay under $100 per month across Apify credits, Make operations, and Airtable seats.

I find clients through direct outreach to service businesses—plumbers, landscapers, cleaning companies, and local marketing agencies. I send a short email with a Loom video showing their own public data in a spreadsheet, then explain how I can keep it updated automatically. One video usually gets more replies than a written pitch.

The honest trade-off is fragility. When a website changes its structure or Google updates its maps layout, the scraper breaks. I have to fix the Apify actor before the client receives their data, and if I miss it, the deliverable goes late. There is no support team to patch it for me; I am the developer, the salesperson, and the customer support.

Automation side hustles work because the value is in the outcome, not the code. The client does not care which tool I use. They care that a task that used to take them four hours now takes them zero minutes.

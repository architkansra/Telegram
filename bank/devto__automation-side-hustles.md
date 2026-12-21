# Automation side hustles

# How I Run Automation Side Hustles Alongside a Full-Time Job

I started my first automation side hustle with a $19 Zapier plan and a repetitive data-entry task I hated doing manually. The client paid me $300 to set it up, then $50 a month to keep it running. That single workflow saved them about five hours of manual work every week, and it took me roughly four hours to build. I have repeated that pattern with a dozen clients since then.

Here is how I approach it, what I charge, and where the model falls short.

## The workflows I actually build

I do not build custom software. I connect tools that already exist. The three automation types that bring in steady side income are:

**Invoice generation and delivery**
A client adds a row to a Google Sheet. The automation creates a PDF invoice, emails it to the customer, and logs the sent date back in the sheet. Tools: Google Sheets, Google Docs, Gmail, Zapier.

**Lead enrichment**
A salesperson pastes a list of domains into Airtable. The automation looks up email addresses, appends them to the record, and posts a Slack notification when a new lead is ready. Tools: Airtable, Hunter.io, Slack, Make.

**Content distribution**
A new row appears in a content calendar. The automation formats the text and posts it to LinkedIn, Twitter, and a newsletter platform. Tools: Airtable, Make, Buffer.

## My standard stack

I keep the tool list short so I am not juggling ten different platforms.

- **Zapier** – best for simple, linear workflows. Starts around $19 per month.
- **Make** – better for branching logic and bulk operations. Has a free tier; paid plans start near $9 per month.
- **Google Sheets** – my default database for client-facing inputs.
- **Airtable** – when a client needs a nicer interface than a spreadsheet.
- **Gmail and Slack** – for notifications and outgoing messages.

## Step-by-step: the invoice automation

This is the first workflow I show new clients because it is easy to explain and easy to price.

1. **Set up the trigger sheet**  
   Create a Google Sheet with columns: Client Name, Amount, Due Date, Status, Email, Invoice Link. I leave Status blank by default.

2. **Create the document template**

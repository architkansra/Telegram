# Automation side hustles

# I Sell Small Automations to Local Businesses

I started selling automations after I got tired of copying data from web forms into spreadsheets by hand. The first one I built took a Sunday afternoon. It pulled submissions from a Typeform, added them to a Google Sheet, and sent a confirmation email through Gmail. I charged a local cleaning company $250 to set it up, plus $40 a month to keep it running. That was three automations ago. I now bill between $900 and $1,400 a month from this side work, and every client pays for something I can explain in under five minutes.

Here is how I do it, step by step.

## The stack I actually use

I do not use custom code. My entire stack costs less than $50 a month, and every tool has a free tier good enough to build with before a client pays.

- **Make.com** ($9/month core plan): This is where the logic lives. I connect apps without writing API code.
- **Google Sheets** (free): Acts as the database for every automation. If a client wants to see their data, they open the sheet.
- **Gmail** (free): Handles notifications, invoices, and status updates.
- **DocuGenerate** ($10/month): Turns spreadsheet rows into PDFs. I use it for invoices and service reports.

That is it. No React, no Python, no server maintenance.

## The first automation I sell to every new client

Most local businesses have one process that involves moving information from a website form to a spreadsheet, then emailing someone. I build exactly that.

1. **Trigger**: A new submission hits the client's web form (Typeform, Jotform, or WPForms).
2. **Action 1**: Make.com adds a row to a Google Sheet with the timestamp, name, email, and service requested.
3. **Action 2**: Make.com sends a Gmail to the business owner: "New lead from Jane Doe, needs house cleaning on Tuesday."
4. **Action 3**: DocuGenerate creates a PDF invoice from the sheet row and emails it to the customer.

I build this in Make.com's visual editor. It takes about two hours once you have done it three times. I record a Loom video showing the client how to add a new row or change an email address, so they do not message me for small edits.

## How I find clients without job boards

I do not bid on Upwork or Fiverr. The race to the bottom there pays $30 for a week of work. Instead, I look for businesses with websites that still say "email us to get a quote."

My outreach is one email:

> Subject: Your contact form
>
> Hi [Name],
>
> I filled out the form on your website. Right now, someone on your team is probably copying those submissions into a spreadsheet by hand and emailing you separately.
>
> I built a small automation that does both automatically and sends you a PDF summary every morning. It costs $250 to set up and $40 a month to maintain.
>
> If you want, I can record a 5-minute video showing exactly how it would work with your form.
>
> [My name]

I send five of these a week. One out of ten replies. One out of three replies buys. The math works out to one new client every two weeks.

## Pricing that covers maintenance

I charge a flat setup fee plus a monthly maintenance fee. The setup fee covers my build time. The monthly fee covers the Make.com subscription, DocuGenerate, and my time fixing things when they break.

- Setup fee: $200 to $400, depending on how many apps are involved.
- Monthly maintenance: $35

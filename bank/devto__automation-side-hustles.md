# Automation side hustles

# I Sell Small Automations to Local Businesses

The first automation I sold took me forty-five minutes to build and earned me $350.

A neighborhood roofing company was manually copying new leads from their website contact form into a spreadsheet, then emailing each lead a PDF price list. I connected their form to Google Sheets, added an automatic email trigger, and moved on. That single workflow paid for my entire automation tool stack for the year.

Here is how I run this side hustle, the tools I use, and the trade-off I accept every month.

## The model

I do not build custom software. I sell small, repeatable automations that connect tools a business already pays for. The client keeps their existing apps; I just make them talk to each other so someone stops doing manual data entry.

My typical customers are service businesses with five to twenty employees: cleaning companies, landscapers, accountants, and boutique agencies. They have enough revenue to feel the pain of repetitive admin work, but not enough to hire a developer.

## My stack

I stick to three tools and rarely deviate:

- **Make.com** (or Zapier) for the workflow logic
- **Airtable** or **Google Sheets** as the lightweight database
- **Gmail** or **Outlook** for email triggers and outgoing messages

When I need something those cannot handle, I add **Twilio** for SMS or **PDFMonkey** for generating documents. My total monthly tool cost stays under $60.

## A concrete example

A local bookkeeping client needed to do this every Monday:

1. Download bank statements from a client portal as CSV files.
2. Upload them to a folder.
3. Manually match each transaction to a customer in Airtable.
4. Email the customer a receipt.

I built a Make scenario that watches the folder, parses the CSV, matches transactions by customer email in Airtable, and sends the receipt automatically. The setup took about six hours across two sessions. I charged $900 upfront and $120 per month for monitoring and fixes.

## How I find and scope work

1. **Pick one boring task.** I ask prospects: "What is the thing you or an employee does every week that feels like copying and pasting?" If they can show me the screen while doing it, it is usually automatable.
2. **Record the manual process.** I record a short Loom video of the task being performed. I watch it twice and map every app, button, and data field.
3. **Build with dummy data.** I never test with real customer records first. I create fake rows in Sheets and run the workflow five times before touching production data.
4. **Handover with a screen share.** I walk the client through the finished automation, show them where to find error logs, and give them a one-page document explaining what each step does.

## Pricing

I use a two-part model:

- **Setup fee:** $300 to $1,500, depending on how many apps are involved and whether I need to clean up their data first.
- **Maintenance retainer:** $50 to $200 per month. This covers fixing broken connections, updating field mappings, and minor changes.

Most of my active clients pay between $400 and $1,100 per month in combined fees. I cap my side-hustle load at four clients so it stays under fifteen hours a week.

## The honest limitation

Automations break. An API changes, a password expires, or a client adds a new column to their spreadsheet and the whole scenario stops. I spend roughly one day every month repairing existing workflows instead of building new ones. If you hate troubleshooting other people's tech at odd hours, this side hustle will frustrate you.

## What I would do first

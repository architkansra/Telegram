# Automation side hustles

# How I Run an Automation Side Hustle Without Burning Out

I started this side hustle after a client paid me $300 to stop copying Typeform entries into Google Sheets by hand. The build took me four hours. That was the moment I realized people will pay for the removal of repetitive manual work, not for the technology itself.

Since then, I have sold small automations to roughly a dozen clients. Most are solo operators or small teams who have a process that works but costs them five to ten hours a week in copy-paste labor. I do not sell "digital transformation." I sell one specific outcome: a task that used to require a human now runs without one.

## What I Actually Build

The automations that pay best are usually boring. They fall into three categories:

- **Form intake:** A web form submission creates a record, notifies a Slack channel, and sends a confirmation email.
- **Document parsing:** An email with a PDF attachment gets parsed, key fields are extracted, and the data lands in a spreadsheet or CRM.
- **Status sync:** When a task moves in one project tool, the corresponding record updates in a second tool so the team does not have to enter it twice.

I rarely build anything that requires custom machine learning or complex AI. The money is in reliable, deterministic workflows.

## My Stack

I keep the toolbox small so I can support what I build.

- **Make.com** for the majority of workflows. It handles multi-step logic better than Zapier, and the visual scenario editor makes it easy to show a client exactly how data moves.
- **Zapier** only for very simple two-step connections where speed matters more than flexibility.
- **Airtable** as a lightweight database when the client does not have one. It is easier to explain to non-technical clients than PostgreSQL.
- **Gmail and Google Workspace** triggers because most small businesses already live there.
- **Python** with `pdfplumber` or `pypdf` when I need to extract text from PDFs that Make cannot handle natively.

I avoid building on top of platforms that change their API weekly. Stability matters more than novelty when you are the only person on call.

## A Real Build: Invoice Intake

Here is a concrete example of a build I have delivered more than once.

**The problem:** A client receives invoices as PDF attachments in a shared Gmail inbox. Someone opens each email, downloads the PDF, opens it, copies the invoice number, vendor name, and total into a Google Sheet, then messages the bookkeeper on Slack.

**The build:**

1. Make watches the Gmail inbox for emails with a specific label and a PDF attachment.
2. The scenario downloads the attachment and sends it to a PDF parsing module.
3. Extracted fields (invoice number, vendor, amount, date) are mapped to columns in a Google Sheet.
4. A new row is created in the sheet.
5. Make sends a Slack message to a channel: "New invoice logged: Vendor X — $1,200.00."
6. If parsing confidence is low, the scenario routes the email to a "review" label instead of writing to the sheet.

**Time to build:** About six hours, including testing with three sample invoices.  
**Charge:** $600 flat for the build, $80 per month for monitoring and minor fixes.

## Pricing and Time

I price by the build, not by the hour, because clients care about the result and I get faster as I reuse patterns.

- Simple two-app sync: $250–$400
- Multi-step workflow with parsing and notifications: $500–$900
- Monthly maintenance retainer: 10 to 20 percent of the build fee, covering

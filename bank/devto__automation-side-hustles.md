# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I build small automations for freelancers and solo operators, then charge a setup fee plus a monthly maintenance retainer. The work is repeatable, the tools are inexpensive, and the barrier to entry is lower than most people assume.

## What I actually sell

Most of my clients do not want a digital transformation. They want one boring task to stop eating their afternoons. The automations I sell most often are:

- **Lead enrichment:** A form submission hits a spreadsheet, the automation looks up the company domain, appends industry and size, and Slacks the sales owner.
- **Invoice chasing:** When an invoice passes its due date in a billing tool, the automation sends a polite reminder email and logs the touch in a CRM.
- **Content cross-posting:** A new row in an Airtable base triggers posts to three social platforms with platform-specific formatting.
- **Client onboarding:** A signed contract creates a folder structure, copies a project template, adds the client to a mailing list, and sends a welcome sequence.

I do not build custom software. I connect tools the client already pays for.

## My stack

I keep the stack small so I can support it without a dedicated engineering team.

- **Make.com** for the bulk of workflow logic. It handles multi-step branches better than Zapier for my use cases, and the operations pricing fits low-volume side-hustle work.
- **Zapier** only when a client already has a paid Zapier account and refuses to add another tool.
- **Airtable** as the lightweight database when the client needs a visual interface.
- **Google Sheets** when the client already lives in spreadsheets and wants to edit data directly.
- **Python (pandas, openpyxl)** for the rare jobs that require cleaning messy Excel exports before they enter an automation.

Monthly tool costs for a typical client automation run between $20 and $60, depending on whether they need upgraded plans on Make or Airtable.

## A concrete example

Here is a workflow I have sold three times with minor variations.

**Trigger:** New row added to a Google Sheet labeled “Leads.”

**Step 1:** Make checks if the email column is empty. If it is, the scenario stops and logs a warning row in a second sheet.

**Step 2:** An HTTP module calls an enrichment API using the company domain from the row. It pulls back industry, employee count, and headquarters.

**Step 3:** The original Google Sheet row is updated with the enrichment data.

**Step 4:** A Slack message is posted to a private channel with the lead name, company, and a link to the row.

**Step 5:** If the employee count is over 200, an email is sent to the account executive with a Calendly link.

Setup time for this pattern is about six hours: two hours to map the fields, two hours to build and test in Make, and two hours to write a handover document. I charge $300 for the build and $60 per month for maintenance, which covers monitoring and fixing breaks when an API changes.

## Pricing and finding clients

I price by the automation, not by the hour. Hourly pricing punishes you as you get faster. My current range is $150 to $500 per build, plus $50 to $150 per month for maintenance. The maintenance fee is what turns a one-time project into a side hustle with recurring revenue.

I find clients in three places:

1. **Former coworkers:** People who know I can build things and have budget authority.
2. **Niche Slack and Discord communities:** Operators in creator economy or agency groups often complain about manual data entry.
3. **Referrals:** One happy client usually knows two others with the

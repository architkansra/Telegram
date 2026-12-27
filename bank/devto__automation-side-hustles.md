# Automation side hustles

# How I Run a Small Automation Side Hustle

I started selling small automations after I built a script that moved form submissions into a spreadsheet and emailed the client. It took me four hours to build and saved them five hours of manual work every time they ran the report. I charged $450 for that first project. Two years later, I still take on a few automation clients each month while keeping a full-time job.

Here is how I structure the work, the tools I use, and what I charge.

## The services I actually sell

I do not sell "digital transformation." I sell one narrow outcome: move data from point A to point B without a human copying and pasting it.

The three requests I get most often are:

1. **Lead capture.** A website form or social media message lands in an inbox, and someone manually types it into a CRM or spreadsheet. I connect the source to the destination and add a confirmation email.
2. **Status updates.** A team updates a project board, and a client needs a PDF summary every time a status changes. I generate the document and send it automatically.
3. **Data cleanup.** A monthly export from a vendor has inconsistent names, dates, or line items. I write a script to normalize it before it reaches the accounting team.

## My stack

I keep the toolbox small so I do not spend my side-hustle hours learning new platforms.

- **Make** for visual workflows. It handles most app-to-app connections and costs less than Zapier at the volume I run.
- **Airtable** when a client needs a simple database with a frontend they can edit.
- **Google Sheets** when the client already lives in Google Workspace and just needs a sheet that stays updated.
- **Python with BeautifulSoup** for scraping sites that do not offer an API. I run these scripts on a $5-per-month virtual private server.
- **Gmail API** and **SendGrid** for transactional emails. I avoid generic marketing tools because clients usually want receipts, welcome messages, or alerts, not newsletters.

## Pricing I use

I quote flat fees for defined deliverables and hourly rates for open-ended fixes.

- **Simple workflow:** $300 to $500. Example: form submission to spreadsheet plus one email. Usually takes me three to six hours including testing.
- **Multi-step workflow:** $750 to $1,200. Example: scrape a directory, enrich the data, create an Airtable record, and notify a Slack channel.
- **Hourly support:** $75 per hour. This covers maintenance when an API changes or a workflow breaks.

I do not charge ongoing retainers unless the client wants me to monitor the automation. Instead, I sell the build and offer a 30-day bug-fix window. After that, repairs are billed hourly.

## A typical project, step by step

1. **Record the manual process.** I ask the client to record a five-minute video of themselves doing the task. I watch it once and write down every click, copy-paste, and decision point.
2. **Draw the workflow.** I sketch the steps on paper: trigger, action, condition, output. If there are more than eight steps, I simplify before I build anything.
3. **Build in a sandbox.** I use dummy data and a test email address. I never connect to a client’s live production database on the first run.
4. **Add error handling.** I set up the workflow to send me an email if a step fails, so I find out before the client does.
5. **Handoff.** I record a three-minute Loom video showing the client how to turn it on, where to find the logs, and who to email if something stops.

## The honest limitation

Automations break when third-party

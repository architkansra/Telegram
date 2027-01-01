# Automation side hustles

# How I Built a Repeatable Automation Side Hustle

I started selling small automations after I got tired of manual data entry in my own freelance work. The first one I sold was a two-step Zapier flow that moved Typeform entries into a Google Sheet and posted a Slack notification. I charged $150 for setup and $40 per month for maintenance. I now run a small pipeline of automation retainers for local service businesses and niche agencies.

## Why small automations sell

Most businesses have repetitive tasks that cost an employee a few hours every week. They do not want to hire a developer, and they do not want to learn how to build workflows themselves. They want someone to connect the tools they already use and hand them a working system.

The tasks I automate most often are:

- Moving form submissions into a CRM or spreadsheet
- Parsing email attachments and entering the data into accounting software
- Round-robin lead assignment between sales reps
- Posting content from a CMS to social channels
- Sending follow-up sequences based on spreadsheet status changes

## The stack I use

I keep my toolset small so I can support what I build.

- **Make** (formerly Integromat) for multi-step workflows with filtering and routing
- **Zapier** for simple one-to-one connections when the client already pays for it
- **Airtable** as a lightweight database and client-facing dashboard
- **Google Apps Script** for Google Workspace-specific automation
- **Python** with `pdfplumber` and `pandas` when I need to extract data from invoices or bank statements
- **Gmail API** and **Google Drive API** for file-watching workflows

I avoid custom-coded backends unless the task truly requires them. A side hustle should be maintainable by one person.

## A concrete example

One of my steady clients runs a property management company. Their leasing agents were copying tenant application details from emails into a spreadsheet and then into their property management platform.

I built this flow:

1. Gmail watches a shared inbox for messages with the subject "New Application"
2. A Python script parses the PDF attachment and extracts name, phone, desired move-in date, and employer
3. Make creates a record in Airtable if the email address is not already there
4. Make sends a Slack message to the leasing team with a link to the Airtable record
5. Once the agent changes the status to "Approved," Make pushes the data to their property management tool via webhook

I charged $900 for the build and $120 per month for maintenance and monitoring.

Another client pays $600 upfront plus $75 per month for a lead routing system that takes Webflow form submissions, assigns them round-robin in Airtable, emails the assigned rep, and creates a deal in HubSpot.

## How I price the work

I use a two-part model: a build fee plus a monthly retainer.

- Build fees range from $400 to $1,500 depending on the number of steps and whether I need custom code
- Retainers range from $50 to $200 per month depending on how many runs the workflow executes and how much monitoring I provide

If I estimate a workflow will take me six hours to build and test, I quote a flat project fee based on value, not hourly. The retainer covers API changes, credential rotation, and minor adjustments.

## How I find clients

I do not rely on a single channel.

- **Direct outreach:** I find agencies that use a specific stack, record a two-minute Loom video showing a manual task they likely do, and send it with a short note proposing an automation.
- **Marketplaces:** I take small fixed-price jobs on Upwork to get

# Automation side hustles

# How I Run Automation Side Hustles Without Quitting My Day Job

I built my first paid automation while working a full-time job. A small e-commerce owner needed someone to copy order details from a marketplace into a shipping spreadsheet twice a day. I wrote a Python script that pulled the orders through an API and pushed them into Google Sheets. They paid me $150 to set it up and $40 a month to keep it running. That was the moment I realized automation side hustles are not about building complex software. They are about removing repetitive manual work that someone already pays for.

Here is how I approach it, the tools I use, and the numbers behind it.

## What counts as an automation side hustle

I define it as a repeatable digital task that a business does manually, which I replace with a system that runs on a schedule or trigger. The client pays for the build and usually a monthly maintenance fee. I do not build custom apps. I connect existing tools.

Common examples I have worked on:
- Moving form submissions from a website into a CRM and sending a welcome email
- Scraping public pricing from competitor websites and updating a client spreadsheet weekly
- Posting the same content across multiple social platforms from one source
- Converting PDF invoices into accounting software line items

## The stack I actually use

I keep the toolbox small. Learning too many platforms slows me down.

- **Make.com** (formerly Integromat): My main workflow builder. It handles HTTP requests, data transformation, and scheduling better than most alternatives for the price.
- **Zapier**: Only when a client already pays for it and needs something simple like Gmail to Slack.
- **Python with BeautifulSoup and Requests**: For scraping public websites when no API exists.
- **Apify**: For ready-made scrapers when I do not want to maintain my own browser automation.
- **Google Sheets and Airtable**: As lightweight databases for clients who do not want a real backend.
- **Hunter.io**: For finding email addresses when I do outreach for my own clients.

I do not use low-code platforms that lock data behind proprietary formats unless the client specifically asks. I want to be able to hand off a working system and walk away.

## A concrete example: lead enrichment

One of my most repeatable side hustles is lead enrichment. A sales team exports a list of company domains from LinkedIn Sales Navigator. They need the company size, industry, and a decision-maker email for each domain.

My workflow:
1. The client uploads a CSV of domains to a Google Sheet.
2. Make.com watches that sheet for new rows.
3. For each domain, it calls an enrichment API to get company metadata.
4. It calls Hunter.io to find email addresses associated with that domain.
5. It writes the results back to adjacent columns in the same sheet.
6. It sends the client a Slack message when the batch is complete.

I charge $120 to build this workflow and $35 per month for maintenance. Setup takes about two hours. Once it is running, it needs almost no attention unless the enrichment API changes its response format.

## Pricing I have used

- **One-time build fee:** $75 to $300, depending on the number of apps connected and whether custom code is required.
- **Monthly maintenance:** $25 to $60 per automation. This covers monitoring, fixing broken connections, and minor tweaks.
- **Hourly consulting:** $80 per hour if the client wants me to teach their team how to modify the workflows themselves.

I do not charge by the hour for the build itself. I charge for the outcome. If a task used to take an employee five hours a week and my automation does it in seconds, the value is obvious even at a few hundred dollars.

## How I find

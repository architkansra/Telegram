# Automation side hustles

# How I Run Automation Side Hustles Without Hiring Developers

I charge $500 to set up a system that takes form submissions from a website, enriches them with public company data, and delivers them into a Slack channel where a sales team can act on them. The client pays me once to build it, then pays a smaller recurring amount to keep it running. I do not employ developers. I use no-code platforms, a little Python, and a strict rule about which workflows are worth automating.

Here is how I structure the work, the tools I use, and where it falls short.

## The stack I actually use

I keep my toolbox small so I can support what I build.

- **Make.com** for visual workflows. It connects apps without writing glue code, and I can hand the scenario to a client if they want to tweak it later.
- **Airtable** as a lightweight database. Clients can edit records in a spreadsheet-like interface without breaking the automation.
- **Google Sheets** for client-facing dashboards. It is familiar, free, and easy to share.
- **Python with Playwright** for scraping websites that do not offer an API. I run these scripts on a cheap virtual private server.
- **Gmail API** and **SendGrid** for sending automated emails that do not land in spam folders.
- **OpenAI API** for summarizing long-form content before reposting it.

## A repeatable offer: lead delivery

This is my most common side hustle. A business wants leads from a specific directory, marketplace, or competitor listing, but they do not want to copy-paste them by hand.

**Step 1:** I ask the client for the source URL and the fields they need—usually name, email, company, and location.

**Step 2:** I check if the site has a public API. If it does, I pull data directly. If not, I write a Playwright script that navigates the site, extracts the fields, and saves them to a JSON file.

**Step 3:** I send the data to Airtable through Make.com. The automation deduplicates records by email address so the client does not get the same lead twice.

**Step 4:** I add a final step that emails the client a CSV every time ten new leads are collected, or posts a summary to their Slack workspace.

I charge $300 to build the workflow and $150 per billing cycle for maintenance. Most clients stay for six to twelve months because manually collecting leads is slower than paying me.

## A second offer: content reposting

Some clients publish blog posts or newsletters and want them reposted to LinkedIn and Twitter with a short summary.

I build a Make.com scenario that watches an RSS feed. When a new item appears, the scenario sends the text to an LLM API for a 100-word summary, then posts the summary and link to the client's social accounts. I charge $400 to set this up. The client pays for their own API credits and social tool subscriptions.

## Pricing and numbers

I price by the project, not by the hour. A simple two-app automation takes me four to six hours and sells for $250 to $400. A multi-step system with scraping, enrichment, and delivery takes fifteen to twenty hours and sells for $800 to $1,200. Recurring maintenance is usually 20 to 30 percent of the build price.

I keep my overhead under $50 per month across server costs, Make.com operations, and API usage. Everything beyond that is profit.

## Getting the first client

I look for businesses doing manual copy-paste work. A real estate agent entering leads from Zillow into a spreadsheet. A recruiter copying job postings into an Airtable

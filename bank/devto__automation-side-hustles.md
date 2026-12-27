# Automation side hustles

# How I Build Small Automation Side Hustles

I sell small automations to local businesses. Not full digital transformations. Just the boring, repetitive tasks that someone is already doing by hand every morning. A property manager copying rental listings into a spreadsheet. A boutique owner reconciling PayPal payments with an inventory sheet. A consultant manually emailing PDF contracts after a Calendly booking.

These are the jobs I automate. They pay well, they do not require a venture-backed stack, and they rarely need ongoing feature work once they are stable.

## What I actually sell

My side hustle is narrow: I take one manual workflow that lives across two or three tools and replace the human middleman with a script or a no-code flow. The deliverable is usually a documented automation plus a short handover video. I do not build custom dashboards or mobile apps.

The tools I keep in regular rotation:

- **Make** for multi-step workflows with conditional logic
- **Zapier** only for very simple one-to-one connections
- **Python with Playwright** when a website has no API and I need to scrape structured data
- **Airtable** as a lightweight database and frontend for non-technical clients
- **Google Sheets** when the client already lives there and refuses to migrate
- **Gmail and Outlook APIs** for email parsing and outbound messages

I rarely write more than a few hundred lines of Python for a single client. Most of the value is in mapping the process correctly, not in elegant code.

## A concrete example

A real estate agent paid me to monitor a regional listing portal and deliver new properties that matched specific criteria: under $450,000, at least three bedrooms, within a certain school district. The agent was checking the portal manually twice a day and texting listings to buyers.

I built a Playwright script that:
1. Logs into the portal with a dedicated client account
2. Runs the search query every four hours
3. Parses price, address, bedroom count, and listing URL
4. Writes new matches to an Airtable base
5. Sends a formatted email digest to the agent and her buyer list

The build took about six hours across two days. I charged $900 for setup and $150 per month for monitoring and maintenance. The client canceled her part-time virtual assistant within two months because the digest covered 90 percent of the assistant’s listing work.

Another example: an e-commerce store needed order data routed from Shopify into Airtable, then to a supplier via Slack when inventory dropped below a threshold. I built that in Make in roughly four hours. Build fee was $1,200. Ongoing maintenance is $200 per month, mostly for API credential refreshes and occasional field mapping changes.

## Pricing and packaging

I price automation work in two parts: a build fee and a monthly retainer.

- **Build fee:** $500 to $2,500 depending on complexity and number of tools involved
- **Monthly retainer:** $100 to $400 for monitoring, error handling, and minor adjustments
- **Hourly custom work:** $100 to $150 if a client wants a one-off script without ongoing support

I do not charge by the hour for the build anymore. Clients fixate on clock time when they see a script run in seconds. They pay for the outcome: hours saved per week and fewer manual errors.

## How to start without quitting your job

Pick one boring task you have seen someone do manually. It should meet three conditions:

1. It happens on a schedule or trigger (daily, weekly, or when a form is submitted)
2. It moves data between tools the client already pays for
3. The client can quantify the pain (hours

# Automation side hustles

# I Sell Boring Automations as a Side Hustle

The first automation I sold was a bridge between Typeform and Google Sheets that routed new inquiry submissions to a Slack channel and tagged them by priority. The client paid $450 for the setup and $120 per month for maintenance. It took me about eight hours to build and test. I have repeated that pattern with three other clients since then, and the work has become my primary side income.

I do not build flashy bots or promise passive income while I sleep. I sell boring, repetitive process fixes. A law firm needed intake forms to populate a case-management spreadsheet. A boutique agency wanted invoice data pulled from emailed PDFs and logged in Airtable. A consultant asked for a weekly report that merged Stripe revenue with Google Ads spend. The tasks are unglamorous, which means there is less competition and clients understand the value immediately.

## The tools I actually use

I keep the stack small so I do not spend my free time learning new platforms.

- **Make.com** for visual workflow automation. It handles multi-step logic better than Zapier for complex scenarios, and the operations pricing scales predictably.
- **Zapier** for simple one-to-one connections when a client already has it and does not want to learn a new tool.
- **Airtable** as a lightweight database when the client needs a usable interface, not just a spreadsheet.
- **Google Sheets** for clients who want to see and edit raw data themselves.
- **Python with BeautifulSoup and Selenium** for scraping public directories or pulling data from sites without APIs. I only use this when no prebuilt connector exists.
- **Gmail and Slack** for notifications and triggers.

Monthly tool costs stay under $60 across all client accounts because most run on free or starter tiers until volume justifies an upgrade.

## A real workflow example

Here is a client onboarding automation I built for a design studio:

1. A potential client fills out a Typeform.
2. Make watches for new submissions.
3. If the budget field is above $5,000, the lead is added to an Airtable base labeled "High Priority" and a message posts to the owner's Slack.
4. If the budget is below $5,000, the lead goes to a "Nurture" view and receives an automated email with a pricing guide.
5. Once a week, Make pulls all new leads into a Google Sheet the studio uses for pipeline review.

The studio owner told me this saved them about five hours per week of manual copying and follow-up. I charged $600 for the build and $100 per month to monitor the workflow and fix breaks.

## Pricing and quoting

I quote in two parts: a build fee and a monthly retainer.

Build fees range from $300 to $1,200 depending on the number of apps, steps, and whether I need custom code. Retainers range from $75 to $200 per month. The retainer covers monitoring, minor edits, and fixing broken connections when an API changes.

I do not charge by the hour for the build because clients fixate on the clock. I price by the outcome: "This will save you six hours per week" is easier to sell than "This will take me ten hours."

## The honest trade-off

You become the on-call support. When a client changes a field name in their CRM or an API updates its authentication, the automation breaks and the client expects a fix quickly. A side hustle that is supposed to run in the evenings can turn into urgent Slack messages at 9 p.m. I mitigate this by setting clear support windows in the contract, but the responsibility never fully disappears.

## How to start

Pick one manual task you or someone you know does weekly. Map every step

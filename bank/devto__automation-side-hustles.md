# Automation side hustles

# How I Run an Automation Side Hustle Without Quitting My Job

I once spent four hours manually copying form submissions into a spreadsheet before I realized the client was paying me $200 to do it. That was the moment I stopped selling my time and started selling the workflow itself.

Here is how I build and sell small automations as a side hustle, the exact stack I use, and the one trade-off I accept.

## What I actually sell

I do not sell "digital transformation." I sell one specific outcome: data stops being copied by hand between two tools a business owner already uses.

Common examples I have built:
- Website contact form submissions get added to Airtable, trigger a Slack notification, and create a row in a Google Sheet for the owner’s weekly review.
- New e-commerce orders are checked against a supplier spreadsheet, and a purchase order email is drafted automatically.
- Leads from a Facebook Lead Ads form are enriched with a company domain lookup and pushed into a CRM.

The client pays a build fee plus a small monthly retainer to keep it running.

## My stack

I keep the tool list short so I am not learning a new platform every time.

- **Make** (formerly Integromat): The glue between apps. I use it for 90% of workflows because the visual scenario builder makes it easy to show a client exactly how data moves.
- **Airtable**: Acts as a lightweight database when the client does not have a CRM.
- **Google Sheets**: Used when the client wants to open a familiar file and see the results.
- **Gmail / Outlook**: For sending the automated emails and drafts.
- **Python with BeautifulSoup and Selenium**: Only for jobs where no native integration exists and I need to scrape or click through a website.

I do not use custom code unless the job requires it. Maintenance time goes up fast with custom scripts.

## How I find work

I look for businesses that are already paying for software but are still doing manual data entry. My usual sources:

- Local business Facebook groups where someone asks, "Is there an easier way to get these leads into my sheet?"
- Cold emails to service businesses with online contact forms that send no auto-reply.
- Freelance platforms, but only for fixed-price projects, never hourly.

When I reach out, I do not say "I can automate your business." I say something like: "I saw your contact form. Right now those submissions probably go to an inbox and get copied by hand. I can connect it directly to your spreadsheet and notify your team in Slack. Build fee is $350, then $60 a month to keep it running."

## Pricing I use

- **Build fee:** $250 to $600 per workflow, depending on how many steps and apps are involved.
- **Monthly maintenance:** $50 to $150 per workflow. This covers API changes, error monitoring, and small adjustments.
- **Retainer example:** One client pays me $400 a month to maintain five automations and build one new one per quarter.

I invoice upfront for 50% of the build fee, then the rest on delivery.

## A real build I can walk through

A client wanted new website inquiries logged and assigned to one of two salespeople based on location.

1. I connected the website form to Make using a webhook.
2. Make parsed the incoming JSON and looked up the state in a Google Sheet that mapped regions to sales reps.
3. Make created a record in Airtable with the lead details and assigned owner.
4. Make sent a Slack direct message to the assigned rep with a link to the Airtable record.
5. Make sent a confirmation email to the customer through Gmail.

Total build time: about three hours. I charged $450 plus $7

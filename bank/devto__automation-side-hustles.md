# Automation side hustles

# Selling Small Automations as a Side Hustle

A local marketing agency paid me $800 to move form submissions from their website into a Google Sheet and send a Slack alert whenever a new lead arrived. The setup took four hours. That was my first paid automation, and it taught me that businesses will pay for the removal of manual busywork even when the underlying task is simple.

I run this as a side hustle alongside full-time employment. I do not build enterprise platforms. I build small, bounded workflows that connect tools a business already uses. Here is how I structure the work, what I charge, and where it breaks down.

## The Offer

I sell one thing: a workflow that moves data from point A to point B without a human copying and pasting. Common requests I have fulfilled:

- Website contact form submissions logged into a spreadsheet and routed to the right salesperson
- E-commerce order details pulled into an accounting tool and flagged for fulfillment
- New calendar events converted into project tasks with reminder emails
- Social media captions pushed from an Airtable base to multiple platforms

The value proposition is not fancy AI. It is reliability. A business owner would rather pay a flat fee than spend five hours a week on data entry.

## The Stack I Use

I keep my toolbox small so I can support what I sell.

- **Make.com** (or Zapier for simpler, linear flows): the orchestration layer
- **Google Sheets** or **Airtable**: lightweight databases and client-facing dashboards
- **Gmail** and **Microsoft Outlook**: triggers and notifications
- **Slack**: internal alerts for teams
- **Typeform** and **Tally**: intake forms
- **Webhooks**: when a client’s software does not have a native integration

For anything beyond these tools, I write short Python scripts, usually for parsing PDFs or scraping public directories. I avoid custom software development because it creates support debt I cannot carry on weekends.

## Pricing and Scope

I use two pricing models.

**Flat build fee:** $500 to $1,200 per automation. This covers discovery, building, testing, and a one-week warranty period where I fix logic errors.

**Maintenance retainer:** $100 to $250 per month per active workflow. This covers API authentication refreshes, error monitoring, and minor adjustments.

In practice, I complete one to three builds per month. That keeps the side hustle under ten hours weekly and prevents it from colliding with my main job. I do not offer unlimited revisions. The scope is defined in a short document before I build anything.

## Finding Clients

I do not rely on job boards alone. My best clients come from three sources:

1. **Direct outreach to niche service businesses.** I search for real estate agencies, property managers, and boutique e-commerce stores. I look for public complaints about manual data entry on their social media or reviews.
2. **Referrals from accountants and bookkeepers.** They see their clients struggling with spreadsheet chaos and are happy to introduce someone who can clean it up.
3. **Freelance platforms with specific keywords.** I search for "Zapier," "Make.com," "workflow automation," and "Airtable." I ignore generic "virtual assistant" postings.

When I message a prospect, I reference a specific manual task I noticed and propose one automation, not a digital transformation.

## A Build I Repeated Often

One of my most common setups is a lead intake flow. Here are the exact steps:

1. Client publishes a Typeform on their website.
2. Typeform submission triggers a Make scenario.
3. Make creates a row in a Google Sheet with timestamp, name, email, and service interest.
4. Make sends a Slack message to a private channel tagged `@sales-team`.
5. If

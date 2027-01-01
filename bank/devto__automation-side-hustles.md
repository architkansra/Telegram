# Automation side hustles

# How I Run an Automation Side Hustle Without Burning Out

I started selling small automations after I built one for my own invoicing and realized other people hated the same manual copy-paste work I did. The first client paid me $300 to move form submissions from a website into a spreadsheet and send a Slack alert. Since then, I have sold similar setups to e-commerce stores, agencies, and solo consultants.

## The services I actually sell

Most of my revenue comes from four repeatable workflows:

- **Lead capture to CRM**: Website form submissions go straight into Airtable or HubSpot, with an instant notification to the owner.
- **Invoice follow-up**: Unpaid invoices trigger a reminder email three days after the due date, then a second one a week later.
- **Content cross-posting**: A new blog post or product listing automatically posts to Twitter, LinkedIn, and a newsletter draft.
- **Data sync**: Two apps that do not talk to each other are forced to share customer records without manual CSV exports.

## My stack

I keep the tool list short so I am not maintaining ten different platforms.

- **Make.com** for visual workflows. It handles complex logic cheaper than Zapier once you pass a few hundred tasks per month.
- **Airtable** as a lightweight database when the client needs something more structured than a spreadsheet.
- **Google Sheets** for clients who refuse to learn a new tool.
- **Python with Playwright** for sites that have no API and no official integration. I use this sparingly because scrapers break when page layouts change.
- **Gmail and Outlook** as triggers for email-based processes.

## Pricing model

I charge in three buckets:

- **Audit**: $150 flat. I spend 45 minutes looking at their current process and documenting where time leaks out.
- **Build**: $800 to $2,500 per workflow, depending on the number of apps and the amount of error handling required.
- **Maintenance**: $150 to $400 per month. This covers monitoring, fixing broken connections, and minor tweaks.

## A real project walkthrough

A local landscaping business had leads sitting in a website contact form for days before anyone replied. The owner was checking email manually and often missed messages.

Here is what I built:

1. Website form submission hits a webhook.
2. Make.com parses the name, email, address, and service type.
3. The data creates a record in Airtable.
4. Make sends an SMS to the owner and an email confirmation to the customer.
5. If the owner does not mark the lead as contacted within four hours, a second reminder fires.

Build time: six hours, plus two hours writing a handoff document. Fee: $1,100. The owner told me their average response time dropped from twenty-four hours to under twenty minutes.

## How I find clients

I do not run ads. I use three channels:

- **Cold email** to businesses with visible contact forms. I mention one specific manual task I noticed on their site.
- **LinkedIn posts** with before-and-after screenshots of a workflow, always with the client’s name removed.
- **Referrals** from accountants and bookkeepers who see their clients struggling with data entry.

## The honest limitation

Automation breaks. APIs change, websites update their HTML structure, and a client will inevitably paste a phone number into an email field. When something breaks, the client expects an instant fix because they think the system runs itself. I spend roughly one hour per week just monitoring and patching workflows that used to work fine. If you sell automation, you are also selling ongoing maintenance, not a one-time setup.

# Automation side hustles

# Automating Your Side Hustle Income

## Overview

I build no‑code automations that turn repetitive tasks into billable services. The work fits into a few hours each week and can be scaled by reusing the same templates for multiple clients.

## Choosing a Niche

I look for a task that small businesses perform manually every week. Common examples are:

- Collecting leads from a landing page and entering them into a CRM.
- Posting daily updates to social platforms.
- Generating a weekly performance report from Google Analytics.

For my first side hustle I focused on real‑estate agents who need a fresh list of new listings each Monday.

## Tools and Setup

| Tool | Role | Cost (as of writing) |
|------|------|----------------------|
| Carrd | Simple landing page | $19/year |
| Google Forms | Capture lead data | Free |
| Make.com | Visual workflow builder | Free tier (up to 1,000 operations/month) |
| Airtable | Store and sort leads | Free tier |
| Gmail API (via Google Apps Script) | Send personalized emails | Free |
| Stripe | Receive payments | 2.9 % + $0.30 per transaction |

I started with the free tiers of Make.com and Airtable to keep overhead low. The landing page links to a Google Form; the form’s webhook URL points to a Make scenario.

## Step‑by‑Step Workflow

1. **Create the form** – fields for name, email, property address, and a checkbox for “interested in a call.”
2. **Build the Make scenario** – a webhook trigger receives the form submission, parses the JSON, and adds a new record to an Airtable base.
3. **Add a filter** – only records with the “interested” checkbox are sent to the next step.
4. **Send the email** – a Google Apps Script attached to the Make scenario pulls the lead’s details, drafts a short email, and sends it through Gmail.
5. **Log the activity** – the scenario updates a “Contacted” field in Airtable and writes a timestamp to a separate log table.

The whole scenario runs in under a minute for each submission, and I can duplicate it for other niches by swapping the email template and the Airtable fields.

## Pricing and Delivery

I charge a flat fee of $150 for a set of 20 leads delivered in a CSV file, plus $10 for each additional lead. The delivery process is:

- Export the Airtable view as CSV.
- Attach the file to an automated email sent via Gmail.
- Confirm receipt with the client.

A typical client signs up through the Carrd page, pays via Stripe, and receives the first CSV within 24 hours.

## Honest Limitation

The workflow relies on third‑party APIs (Google Forms, Make.com, Airtable, Gmail). If any of those services change their terms, reduce the free quota, or discontinue the API, the automation may break and require re‑building. This trade‑off means I must monitor the services regularly and be ready to switch tools, which adds a small maintenance overhead.

## Scaling the Side Hustle

- **Reuse templates** – copy the Make scenario, change the form fields, and adjust the email copy for a new niche.
- **Package the service** – create a short PDF guide that explains the process to clients who want to run it themselves.
- **Automate invoicing** – use Stripe’s “subscription” feature to bill clients monthly without manual entry.

By keeping the core automation simple and modular, I can add new clients without a proportional increase in effort.

## Final Thoughts

Automation side hustles let you monetize a skill that

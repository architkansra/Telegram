# Automation side hustles

# How I Turn Small Business Automations Into a Steady Side Income

I make between $300 and $1,500 per build by automating boring admin work for small businesses, plus $50 to $200 a month in retainers for keeping those automations alive. My best week was five small builds. My worst was one build and three support emails. The work is not glamorous, but it is repeatable, and the demand is easy to spot if you know what to look for.

The basic offer is simple: I watch how a business moves data from one place to another, then I remove the manual middle. A lead form becomes a CRM record. A paid invoice becomes a Slack message. A calendar booking becomes a prep checklist. Nothing exotic. The value is that the owner stops copying and pasting.

## Three offers that actually sell

I sell three packages, and I keep the scope tight.

1. **Lead capture cleanup: $300 to $600**
   A form submission triggers a CRM contact, an internal notification, and a follow-up email. I usually build this in Make or Zapier with Airtable or Google Sheets as the buffer. Most clients already have the tools; I just connect them.

2. **Order or invoice routing: $500 to $1,000**
   When a payment clears, the system updates inventory, notifies fulfillment, and creates a task. Stripe webhooks plus a small Google Sheet or Airtable base handle 80% of cases.

3. **Reporting dashboards: $800 to $1,500**
   Weekly metrics pulled from ad platforms, ecommerce, and email into one sheet or Notion page. This one takes longer because data definitions are messy.

I avoid custom code unless the client pays for it. Code turns a side hustle into unpaid support.

## My tool stack

I do not chase new tools. I use a small set and learn its edges.

- **Make** for complex branching and cheaper high-volume runs.
- **Zapier** when the client wants to edit things without me.
- **n8n** on a small VPS when data privacy matters or volume gets high.
- **Airtable** for flexible databases.
- **Google Sheets** when the client lives in spreadsheets.
- **Slack, Gmail, Stripe, Shopify, HubSpot, Calendly** as common endpoints.

I keep a personal "failure log" of scenarios that broke: rate limits, duplicate webhooks, timezone mismatches, and fields that arrive empty. That log is worth more than any course I bought.

## How I find work

I do not run ads. I look for businesses already leaking time.

- I ask local service businesses how they handle new leads.
- I review public job posts for "data entry" or "admin assistant" and pitch the automation instead of the hire.
- I offer a free 20-minute audit: I watch them do one repetitive task, then I estimate the build.
- I ask for referrals only after the first automation has run cleanly for two weeks.

My best clients are boring: plumbers, tutors, small agencies, boutique ecommerce. They have enough volume to feel pain and not enough budget to hire an operations person.

## A concrete build

A tutoring company sent me a Typeform lead, a Google Sheet of tutors, a Calendly link, and a Gmail inbox full of manual replies.

I built this:

1. Typeform webhook sends lead data to Make.
2. Make checks Airtable for tutor availability by subject and time zone.
3. It creates a Calendly scheduling link with the tutor's email as host.
4. It emails the parent with the link and a short intake summary.
5. It adds the lead to a "needs follow-up" view if no booking happens in 48 hours.
6. It posts a daily summary to the owner's Slack channel.

Build time: about 9 hours. Price: $750. Retainer: $75 per month for monitoring and small changes. The owner estimated 6 hours a week saved. I did not verify that number, but she renewed the retainer, so the value was real enough.

## Pricing and margins

I price by outcome, not hours, but I track hours to protect myself.

- Small build: 4 to 8 hours, $300 to $600.
- Medium build: 8 to 16 hours, $600 to $1,000.
- Dashboard build: 16 to 30 hours, $800 to $1,500.

My margin comes from reusing patterns. The first invoice router took 12 hours. The fifth took 3. I do not discount the fifth; I keep the price and improve the margin.

I charge 20% of the build price per month for retainers, with a $50 minimum. That covers monitoring, minor tweaks, and answering "why did this stop?" emails. If a client wants new features, that is a new build.

## The honest trade-off

Automations are not passive income. They are small systems with sharp edges. APIs change. Form

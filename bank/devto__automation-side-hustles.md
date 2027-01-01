# Automation side hustles

# How I Build and Sell Automation Side Hustles

The first automation I sold took four hours to build and paid $250. It watched a Typeform for new entries, copied the data into a Google Sheet, ran a lead-score calculation, and posted a Slack alert to the sales owner. Before I built it, the client was copying and pasting form responses every Monday morning.

That project taught me the core pattern I still use: find a repetitive digital task, move it into an automated workflow, and charge for the time the customer gets back.

## The stack I rely on

I keep the toolbox small so I am not learning a new platform for every client. My standard stack is:

- **Make** for multi-step workflows with conditional logic
- **Zapier** for simple two-app connections when speed matters more than flexibility
- **Airtable** as a lightweight database when the client needs a visual interface
- **Google Apps Script** for sheet-based logic that needs to run on a schedule
- **Python** with Selenium or Playwright when I need to scrape or interact with a site that has no API

I do not build custom software. I connect tools the client already pays for.

## One repeatable workflow I sell

A common package I offer is lead intake and enrichment. Here is how it works step by step:

1. A prospect fills out a website form.
2. Make captures the submission and sends the email address to an enrichment service.
3. The enriched data—company size, industry, LinkedIn profile—gets written to Airtable.
4. If the lead score is above a threshold, Make creates a task in the client’s CRM and sends a Slack message to the assigned rep.
5. If the score is low, the lead goes into a nurture spreadsheet instead.

I can build this in an afternoon. The client saves roughly five hours of manual data entry per week.

## Pricing and packaging

I price in two parts: a build fee and a maintenance retainer.

- **Build fee:** $400 to $1,200 depending on the number of apps and conditional branches.
- **Maintenance:** $150 to $300 per month to monitor runs, fix broken connections, and handle minor changes.

One client pays me $600 upfront plus $200 monthly for a workflow that processes customer onboarding data. Another pays $900 once for a monthly reporting automation with no retainer, because their internal team handles upkeep.

I do not charge by the hour for the build. I charge for the outcome. If I can finish in three hours or ten hours, the client pays the same flat fee.

## Finding clients without a platform

I get most of my work through direct outreach, not marketplace bidding. My process:

1. Pick a niche—property management firms, independent insurance agencies, or e-commerce brands using Shopify.
2. Find ten businesses in that niche that use at least two cloud tools but still have obvious manual handoffs.
3. Send a short email pointing to one specific task I can automate, with a Loom video showing the current manual steps and a mockup of the automated version.
4. Offer a fixed-price pilot. If it works, we discuss a retainer.

Referrals follow naturally. One automation for a lead intake process usually leads to three more requests from the same company.

## The honest trade-off

The biggest downside is dependency on third-party APIs. When a platform changes its authentication or endpoint structure, a workflow I built can break overnight. Under my maintenance agreement, I fix it, but that eats hours I had planned for new builds. If you do not want to be on call for someone else’s tech stack, automation side hustles will frustrate you.

## Getting started this month

Pick one task you or someone you know does manually

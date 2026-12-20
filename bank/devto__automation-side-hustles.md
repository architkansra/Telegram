# Automation side hustles

# I Sell Automated Lead Research to Small Agencies

I run a side business that turns public business data into verified lead lists for marketing agencies. I do not cold call. I do not send spam. My product is a clean spreadsheet of names, emails, and company details, delivered on a schedule the client chooses.

The core of the operation is a Make scenario that watches a Typeform intake. When a client submits their ideal customer profile—industry, location, employee count—the scenario fires a Google Places search for matching businesses, passes the domains to Hunter.io for email discovery, and writes valid results to an Airtable base. Invalid or missing emails get filtered out automatically. Once the list hits the minimum count, I get a Slack notification, export a CSV, and email it to the client.

Here is the exact stack I use:

- Typeform for client intake
- Make.com for workflow orchestration
- Google Places API for business discovery
- Hunter.io for email verification
- Airtable for lead storage and deduplication
- Gmail for delivery

Pricing is straightforward. I charge $0.50 per verified lead with a 500-lead minimum per order. Most clients order between 1,000 and 3,000 leads per month. My monthly revenue from this side hustle ranges between $1,200 and $1,800, depending on order volume. API and tool subscriptions cost me under $40 per month. Building the initial automation took one weekend. Onboarding a new client takes about four hours, mostly spent clarifying their target criteria and testing the first batch.

The honest limitation is platform dependency. If Hunter.io changes its pricing or Google tightens Places API quotas, my automation breaks. I have spent entire weekends rebuilding scenarios because a third-party endpoint changed without notice. That maintenance time is unpaid and directly eats into the margin. I mitigate it by keeping backup data providers documented, but I cannot eliminate the risk entirely.

If you want to start something similar, pick one narrow task that businesses currently do by hand—lead research, invoice parsing, social media caption formatting, or review aggregation—and automate just that one handoff. Do not try to replace an entire department. Sell the output, not the software.

# Automation side hustles

# Automation Side Hustles: What Actually Paid Me (and What Didn't)

I have tried three automation side hustles: selling workflow templates, building custom automations for small businesses, and charging monthly retainers to keep those automations alive. Only two of them were worth the time, and the winner surprised me.

The template store looked easiest. I packaged common Zapier and Make workflows—lead capture to Google Sheets, form submission to Slack, invoice reminder to Gmail—and listed them for $19 to $49 each. The problem was support. Buyers expected “set it and forget it,” then emailed me when a field name changed or an API token expired. I spent more time in support threads than I made in template sales.

Custom builds paid better. I charged fixed prices based on complexity, not hours: $150 for a simple two-app workflow, $350 for a multi-step lead routing system, and $900 for a reporting pipeline that pulled data from Stripe, Shopify, and Google Ads into a weekly Google Sheets dashboard. A typical $350 build took me four to eight hours, including testing and documentation. That put the effective hourly rate in a healthy range for side work.

The retainers were the quiet moneymaker. After handing over a build, I offered a $40 to $120 per month maintenance plan: error monitoring, API key rotation, small field changes, and a monthly check-in. Not every client wanted it, but the ones who had automations touching revenue usually did. Three retainers at $80 each covered a meaningful chunk of my monthly expenses without requiring new sales work.

The stack stayed boring on purpose. I used n8n for complex logic, Make for visual workflows, Zapier when a client already had an account, Google Sheets as a lightweight database, Google Apps Script for custom transformations, Airtable for operations tracking, and Loom for handover videos. Boring tools meant fewer surprises and easier client handovers.

If I were starting again, I would not build a portfolio first. I would find one painful, repeated task in a business I already understood, build the smallest working version, and offer it for a fixed price plus optional maintenance. My best early project was an overdue invoice reminder flow: it checked a sheet, filtered invoices older than seven days, sent a polite email through Gmail, and logged the result back to the same sheet. Small, specific, and easy to explain.

The honest limitation is that automation is not passive income. APIs change, accounts disconnect, and clients change their process without telling you. A workflow that works perfectly on day one can fail silently two weeks later if an upstream field is renamed. I learned to add error alerts, store raw payloads, and write handover docs that explained not just how to use the automation, but what to check when it breaks.

The part I enjoy most is the diagnostic work. When a client says, “This used to work,” I open the execution history, compare the last successful run with the failed one, and usually find the change in ten minutes. That troubleshooting skill is what separates a builder from a template seller.

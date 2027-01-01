# AI agents

# I built three AI agents to handle my online earnings

I used to spend four hours every week logging into affiliate dashboards, copying conversion data, and formatting invoices. Now I let AI agents do it.

Here is my stack: n8n for workflow orchestration, a headless browser agent to log into dashboards, and a small language model script that extracts earnings totals and drops them into a Google Sheet.

The setup took one weekend. Agent one checks three affiliate networks on a fixed schedule. Agent two compares the totals against my spreadsheet and flags anything off by more than 5 percent. Agent three drafts a payment request email to my accountant when thresholds are met.

The agents caught a $420 discrepancy I would have missed. That covered the API costs for several cycles.

The trade-off: when a dashboard changes its login flow or adds a new CAPTCHA, the agent breaks. I spend about 30 minutes fixing it, and during that window I pull the data manually.

I do not let agents move money. They only read, compare, and draft. I click send.

That boundary is what keeps the system running without waking up to an empty account.

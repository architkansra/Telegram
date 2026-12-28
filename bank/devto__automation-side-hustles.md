# Automation side hustles

# Automating Small Business Tasks: My Side Hustle Setup

I charge $450 to move data from Typeform to Airtable and send a Slack alert. That single automation takes me about two hours to build once I have the client’s credentials, and it runs without me touching it again unless something breaks. That is the core of my side hustle: I find repetitive digital tasks small business owners do by hand, and I build them a machine that does it instead.

Here is how I run it, what I charge, and where it falls short.

## The services I actually sell

I do not sell “digital transformation.” I sell three specific fixes that come up over and over:

1. **Lead intake to CRM.** A website contact form or Typeform submission gets logged in Airtable, the owner gets a Slack DM, and an auto-reply email goes to the lead.
2. **Invoice processing.** Emails with PDF attachments get parsed, the line items go into Google Sheets, and a summary is posted to a bookkeeping channel.
3. **Content cross-posting.** A new row in Airtable triggers a caption to Buffer, a tweet to Twitter, and a story draft to Instagram.

Each of these is a 2–5 step workflow. I do not build custom software. I connect tools the client already pays for.

## My stack and what it costs

- **Make** (formerly Integromat) for anything with logic, filters, or multiple apps. $9/month for the core plan covers most of my client automations.
- **Zapier** only for dead-simple two-step zaps when the client already has it and does not want another login.
- **Airtable** as the database layer. Free tier works for most small clients; I upgrade to Plus if they need more records.
- **Gmail** and **Outlook** as triggers via IMAP or native connectors.
- **Python with BeautifulSoup** when a client needs data scraped from a site with no API. I run the script on a $5/month DigitalOcean droplet with a cron job.

Total monthly tool cost for me is under $30. I bill the client for any premium accounts they need on their end.

## How I get clients without a portfolio

I do not run ads. I do not post on LinkedIn every day. I go where small business owners complain about manual work.

Once a week, I spend about 90 minutes searching Reddit for threads where someone says “I hate copying and pasting orders” or “I spend all Friday doing data entry.” I reply with a specific observation, not a pitch: “It sounds like your Shopify orders could go straight into Google Sheets. I build that kind of automation. Happy to look at your setup if you want.”

I also message Shopify store owners directly. My hit rate is roughly one closed client for every 15 initial messages. Those clients usually pay $600–$1,200 for the initial build and $100–$250 per month for maintenance.

## A real example

A candle shop owner was manually copying every Shopify order into a shipping spreadsheet, then emailing tracking numbers to customers. It took her about 10 hours a week.

I built a Shopify webhook that sent order data to Make, which wrote a row to Google Sheets and triggered a Gmail with the tracking number once she marked it fulfilled in Shopify. The build took six hours spread across two days.

I charged $700 upfront and $150/month for maintenance and minor changes. She saved roughly 40 hours a month. I made $1,000 in the first month and $150 every month after with almost no work.

## Pricing structure

- **One-time build:** $400–

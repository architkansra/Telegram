# Automation side hustles

# Automating Your Side Hustle Income

I run a handful of automation side hustles that generate steady extra cash without requiring my constant presence. The core of each hustle is a repeatable workflow that can be set up once and then run on its own.

The first hustle I built uses Zapier to watch for new Stripe payments. When a payment lands, Zapier adds a row to a Google Sheet, triggers a Python script on a free‑tier AWS Lambda, and posts the calculated profit to a Slack channel. The script pulls the transaction amount, subtracts the platform fee, and multiplies by a margin factor I defined. In a typical week I see about 30 new transactions, which translates to roughly $400 in net profit. The only manual step is confirming that the Zapier trigger fires; after that the whole chain runs without my input.

The second hustle focuses on price arbitrage. I wrote a Python script that uses BeautifulSoup and requests to scrape product listings from a public marketplace every hour. The script extracts the current price, compares it to the price on a secondary marketplace, and if the difference exceeds a threshold I set, it posts a notification to a Discord webhook. I host the script on AWS Lambda, which runs on a free tier and costs nothing beyond the compute time. Over the past month the notifications have led to about $25 in arbitrage profit, after accounting for the small fees taken by the marketplaces. The limitation here is that the script occasionally misses listings when the site changes its HTML structure, requiring a quick manual tweak to the selectors.

Both side hustles share a common set of tools: Zapier for workflow orchestration, Google Sheets for data storage, Python for logic, AWS Lambda for serverless execution, and Discord or Slack for alerts. I keep the code simple, comment each section, and run the Lambda on a schedule that matches the data refresh rate of the source sites.

One honest trade‑off is the initial time investment. Setting up the Zapier‑to‑Lambda pipeline took me several evenings to debug authentication tokens and error handling. While the ongoing maintenance is minimal, the upfront effort means the income isn’t truly passive from day one. If you’re looking for a completely hands‑off gig, start with a single trigger (for example, a Stripe webhook) and expand gradually as you become comfortable with the tools.

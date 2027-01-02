# Automation side hustles

# Automation Side Hustles I Actually Run (And What Broke)

I started treating small business workflows as a product about four years ago. Not a SaaS, not an agency—just scripts and glue. I charge a flat build fee plus a monthly retainer for maintenance. Three active clients right now, two on pause, one that fired me. Here is the honest version of how this works.

## The Three That Pay

**1. Lead routing for a regional HVAC company**

They were losing leads because technicians texted the office manager instead of logging them. I built a Twilio number that forwards texts to a small Flask app. The app parses the message, checks the sender against a Google Sheet of existing customers, creates a row if new, and pings the dispatcher in Slack with a formatted summary.

- Build time: about 14 hours
- Stack: Python 3.11, Flask, Twilio, Google Sheets API, Slack webhooks
- Price: $900 build, $85/month maintenance
- Net result: their response time dropped from hours to minutes, and they stopped double-booking

The tricky part was parsing free-form texts. Technicians write "Mrs. Chen 4pm thurs unit dead" and expect magic. I gave up on NLP and used a simple regex for phone numbers plus a fallback that just dumps raw text into a "needs review" column. That fallback column is what makes the system survivable.

**2. Invoice chasing for a freelance bookkeeper**

She had 40+ small clients and was spending a Friday every month on reminders. I wrote a script that runs nightly via cron on a $5 DigitalOcean droplet. It reads her QuickBooks export, finds invoices past 14 days, and sends a templated email from a dedicated Gmail account with a payment link. After 30 days it escalates to a different template mentioning late fees.

- Build time: about 10 hours
- Stack: Python, smtplib, cron, QuickBooks CSV export
- Price: $600 build, $50/month
- Net result: she recovered roughly $4,200 in the first quarter that would have slipped

I deliberately did not use the QuickBooks API. OAuth tokens expiring at 2 AM on a Sunday is a failure mode I did not want to debug at midnight. CSV export is dumb and reliable.

**3. Report generation for a small e-commerce brand**

They wanted a weekly inventory and margin report emailed to the owner every Monday. I wired up a Python script that pulls from Shopify's REST API, joins against a supplier cost sheet in Google Sheets, computes margins, renders a PDF with ReportLab, and emails it.

- Build time: about 18 hours
- Stack: Python, Shopify API, Google Sheets API, ReportLab, SMTP
- Price: $1,200 build, $120/month
- Net result: owner stopped manually exporting spreadsheets on Sunday nights

## The One That Fired Me

A real estate agent wanted me to scrape Zillow listings in her zip code daily and alert her to price drops. I quoted $1,500. She agreed. I delivered. Within six weeks Zillow changed their markup and the scraper broke. I fixed it twice. The third time she decided I was unreliable and cancelled the retainer.

She was not wrong. Scraping is a maintenance trap. I no longer take scraping work unless the client understands it breaks and pays hourly for fixes. That single lesson probably saved me hundreds of hours.

## Pricing That Survives

My rule of thumb: charge 3-4x what you think the build is worth, because the real work is not the build. The real work is the 11 PM text when something stops. I price retainers based on how annoying the failure mode is, not how many lines of code exist. The HVAC lead router is 200 lines and pays $85/month. The invoice script is 90 lines and pays $50/month. Both are fair because the cost of them breaking is high for the client and low effort for me to fix.

## Stack Defaults

I default to boring tools:

- Python with requests, pandas, smtplib
- Google Sheets as the database for anything under ~10k rows
- Cron plus a $5 droplet for scheduling, not Zapier, because Zapier's pricing scales badly and clients hate recurring SaaS fees they do not understand
- Flask only when I need a webhook endpoint
- Playwright instead of BeautifulSoup when I actually have to click things

I avoid AWS Lambda for client work. Cold starts and IAM policies turn a 2-hour job into a 2-day job, and explaining it to a non-technical client is impossible.

## The Honest Limitation

Maintenance is the unglamorous half. APIs change, passwords expire, Gmail blocks senders, Google Sheets rate-limits, Shopify deprecates endpoints. Roughly 30% of my monthly hours go to fixing things that were not my fault. If you bill only for builds, this side hustle becomes a part-time job you hate. The retainer is not optional; it is the actual business model.

## Getting The First Client

I did not cold pitch. I asked three friends who run small businesses what task they dreaded. Two gave me the same answer: chasing invoices and moving data between spreadsheets. I built the invoice chaser for one of them for free, recorded a 90-second Loom showing before and after, and she referred me to her bookkeeper friend. That referral became the $600 build plus retainer. The portfolio was one working script and one video.

## What I Would Tell Myself Earlier

- Write a README for every client project. Future you will not remember why a regex has a special case for "LLC".
- Put all credentials in a password manager, never in code. Rotate them on a schedule even if nothing breaks.
- Charge for a kickoff call. Free calls attract people who want free advice.
- Say no to scraping unless the client signs a maintenance agreement at hourly rates.

If you already know Python and can tolerate other people's messy data, this is one of the most honest side hustles I have found. The ceiling is low compared to products, but the floor is high: one or two retainers cover a meaningful chunk of rent, and the work is genuinely useful to the people paying.

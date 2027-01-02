# Zero-cost automation

# My Zero-Cost Automation Stack (And the One Catch Nobody Mentions)

I run a small consulting practice and for the first two years I paid for exactly zero automation tools. Not because I'm frugal for sport, but because the free tiers I actually needed covered roughly ninety percent of what a solo operator does in a week. The other ten percent I handled with a spreadsheet and a twenty-minute Friday cleanup. This is the stack, the real numbers, and the one trade-off that eventually made me reconsider.

## The problem I was solving

My week had three repeating leaks. New leads arrived by email and I'd forget to log half of them. Client onboarding meant sending the same five documents and booking link to every new person. And invoices sat unpaid because nobody (including me) followed up consistently. None of these needed a $300/month "all-in-one" platform. They needed glue.

## The stack

**Google Forms + Sheets as the database.** A form on my site captures name, company, budget range, and preferred start date. Responses land in a Sheet. That Sheet is the single source of truth. Cost: zero. Limit that actually matters: Sheets gets sluggish past roughly 50,000 rows or with heavy formula chains, which for a solo practice takes years to reach.

**Google Apps Script for the brain.** This is the underrated piece. A short script on a time-driven trigger runs every morning at 7am: it checks the Sheet for new rows, sends a templated welcome email with the onboarding doc link and booking link, and marks the row "sent" so it never double-fires. Apps Script gives you a few hundred emails per day on a consumer Google account, which is plenty. The script is about forty lines. I wrote it once and haven't touched it in over a year.

**Make.com free tier for cross-app glue.** One thousand operations per month, free. I use it for three scenarios: Stripe payment received → Slack message to me plus a row update in Sheets; new Calendly booking → Google Doc copy created from a template and shared with the client; form submission with "budget > $5k" → a task created in my to-do app. Each scenario costs two to four operations per run. At my volume I use maybe three hundred a month.

**Calendly free tier for scheduling.** One event type, unlimited bookings, timezone handling, reminders. I only need one event type (a discovery call), so the free plan fits exactly.

**GitHub Actions for anything scheduled and stateless.** A public repo with a cron workflow costs nothing. I use it to ping my own endpoint weekly to keep a free-tier database awake, and to scrape a public RSS feed of industry articles into a reading list. Two thousand minutes per month on private repos; unlimited on public. My workflows use about twelve minutes a month.

**Cloudflare Workers free tier for tiny endpoints.** One hundred thousand requests per day free. I have one Worker that receives a webhook from my form provider, validates a simple shared secret, and writes to Sheets via the Google API. It replaced a Zapier zap that I was going to pay for.

## The one automation, walked through

Here's the lead-to-onboarding flow end to end, because abstract stacks are useless:

1. Visitor fills the form. Form provider POSTs to my Cloudflare Worker.
2. Worker validates the secret, appends a row to Sheets with a timestamp and status "new".
3. Next morning at 7am, Apps Script trigger fires. It reads rows where status = "new", sends the welcome email with onboarding doc + booking link, sets status to "sent".
4. When the client books a call, Calendly webhook fires Make.com, which copies the onboarding template Doc, shares it with the client's email, and adds a row to a "active clients" tab.
5. When an invoice is paid in Stripe, Make.com updates that row to "paid" and posts a Slack message.

Total monthly cost: zero. Total maintenance in the last twelve months: one incident

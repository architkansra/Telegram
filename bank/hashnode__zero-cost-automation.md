# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run for Free

I automate a lot of my side income pipeline for exactly zero dollars a month, and I want to be honest about what that does and does not mean. Zero-cost does not mean free labor. It means free money, spent in time instead of currency. Here is the actual setup.

## The honest definition of "free"

When I say zero-cost, I mean no recurring subscription charges. Every tool I mention has a permanent free tier I stay inside, not a 14-day trial I plan to cancel. I learned the difference the hard way after a "free" tool auto-charged me for two months because I forgot to downgrade. Free-tier means free-tier.

## The stack

**Orchestration: Make.com (free tier, 1,000 operations/month).** I use Make for anything involving three or more apps. Zapier's free tier is 100 tasks/month, which I burned through in three days once. Make gives ten times that. The visual scenario builder is slower to learn than Zapier but the operation budget matters more.

**Scheduling and glue: GitHub Actions on public repos (free) plus Python.** For anything that runs on a cron, I write a short Python script and run it via a GitHub Actions workflow on a schedule. Public repos get unlimited minutes. I have six of these running. They cost nothing and survive reboots because GitHub's infrastructure is the infrastructure.

**Data storage: Google Sheets.** Not glamorous. Works. The API is free, the quota is generous for personal scale, and I already have the account. I tried Airtable's free tier and hit the 1,200 record limit in a month on a single lead list. Sheets does not have that ceiling in practice for my volume.

**Email delivery: Resend (free tier, 3,000 emails/month) or Gmail SMTP via Google Apps Script.** Resend for transactional mail. Apps Script for anything that can tolerate Gmail's sending limits, which is roughly 100 emails per day per account.

**Monitoring: UptimeRobot (free, 50 monitors) and a Telegram bot.** Every automation posts a heartbeat to a Telegram chat I own. If a heartbeat stops for six hours, UptimeRobot pings me. I have caught three silent failures this way.

## A concrete workflow: lead capture to CRM to follow-up

Here is one scenario that runs entirely on free tiers and takes me about four hours per week of maintenance.

1. A form submission hits a webhook on Make.com.
2. Make parses the payload and appends a row to a Google Sheet, which acts as my CRM.
3. A Python script on GitHub Actions runs every morning at 7 AM, reads the sheet, and enriches each new lead with a public profile lookup using a free API with a 1,000-request daily limit.
4. Enriched leads move to a "ready" tab.
5. A second GitHub Actions script sends a personalized first-touch email via Resend, then writes a follow-up date to the sheet.
6. Four days later, a third script sends the follow-up if the lead has not replied. It checks a "replied" column that I update manually when I get a response.

Total manual touch: I read replies and update one column. Everything else is machine work.

## The honest limitation

Free tiers have ceilings, and the ceilings are not negotiable. I hit Make.com's 1,000 operations limit twice in one month during a busy launch, and the fix was not to pay, it was to batch. I rewrote two scenarios to process leads in groups of five instead of one at a time, cutting operations by 80 percent. That took an afternoon and felt like a waste until I did the math and realized I had saved a subscription.

The deeper trade-off is maintenance. Paid tools buy you someone else's uptime guarantee and support queue. Free tiers buy you nothing if they break. I spend roughly three hours a month fixing broken things: a GitHub Action that stopped because a dependency version changed, a Google Sheet API quota I did not know existed, a Make module that renamed a field. That time is real. I just prefer paying it in hours rather than dollars, because my hours are the cheaper currency right now.

## When I actually pay

I break the zero-cost rule in exactly two cases. When a tool sits on the critical path of revenue and a failure costs me a customer, I pay. When free-tier rate limits force me to build complex batching logic that costs more in maintenance than the subscription would, I pay. Everything else stays free. That rule has kept my monthly tooling cost at zero for over a year while the automation handles a workload I could not manage manually.

# Automation side hustles

# I Build Automations for a Living. Here's How I'd Start an Automation Side Hustle From Zero

The first automation I ever sold was a Zap that moved new Typeform responses into a Google Sheet and sent a Slack message. Took me about 40 minutes. The client paid $150. I've been doing this for years now, and the economics still surprise me.

Automation side hustles are real, but the word "automation" hides a lot of different business models. Let me be specific about what actually pays.

## The three models that actually work

**1. Workflow automation for small businesses.** This is the bread and butter. A local real estate agent wants every new lead from their website to trigger a text message, an email, and a row in their CRM. You build it in Make (formerly Integromat) or Zapier, charge a setup fee, and optionally a monthly maintenance retainer. Setup fees range from $200 to $2,000 depending on complexity. Retainers run $50–$300/month for monitoring and small tweaks.

**2. Custom scripts and scrapers.** When no-code tools can't reach the data, you write Python. Playwright or Selenium for browser automation, requests + BeautifulSoup for static scraping, pandas for cleanup. A client who needs weekly competitor pricing data pulled from five sites will pay $500–$1,500 for a script that runs on a cron job. This is where the higher rates are, because fewer people can do it.

**3. Productized micro-services.** Instead of custom work, you sell one specific automation repeatedly. "I'll connect your Calendly to your Notion workspace" for $75 flat. Low margin per job, but you build the template once and clone it. I know someone who sells a single Zapier template pack for $40 and moves a few dozen units a month with zero ongoing work.

## The stack I'd actually recommend

Don't learn everything. Learn this:

- **Make.com** for visual workflows. More powerful than Zapier, cheaper per operation. The free tier is enough to learn on.
- **n8n** if you want self-hosting and zero per-execution cost. Steeper curve, but it's open source and you keep the data.
- **Python + Playwright** for anything a visual tool can't reach. Playwright over Selenium in 2024 and beyond — it's faster, more reliable, and handles modern JavaScript frameworks better.
- **Airtable** as the default database. Clients understand spreadsheets. Airtable is a spreadsheet that thinks it's a database.
- **Google Sheets** when the client already lives there and you shouldn't fight them.

That's it. Don't touch AWS until someone pays you enough to justify the learning curve.

## How I find the first clients

Cold outreach works, but only if you're specific. "I do automation" gets ignored. "I noticed your website form sends leads to your personal email instead of a CRM — I can fix that for $200" gets replies.

The pattern: find a business with an obvious manual bottleneck, describe the fix in one sentence, quote a flat price. Facebook groups for local business owners, Upwork, and direct LinkedIn messages to operations managers at companies with 10–50 employees. The 10–50 employee range is the sweet spot — big enough to have pain, small enough that nobody's hired a dedicated ops person yet.

I'd avoid Fiverr for this. The buyers there want $5 automations and will leave one-star reviews. Bad fit for the work.

## Pricing: what I charge and why

I price on value, not hours. A workflow that saves a business owner two hours a week is worth roughly $200–$400/month to them. I charge a $600 setup fee and $75/month for monitoring. That feels fair to both sides and the math is simple.

For scripts, I quote fixed prices: $400 for a basic scraper, $1,200 for something with login flows and pagination, $2,500+ for anything that needs a dashboard. Fixed prices remove the awkwardness of hourly billing and force me to estimate well.

## The honest limitation

Maintenance is the hidden tax. APIs change. Websites redesign. Zapier deprecates a trigger. That $600 automation you built in March will break in October, and the client will expect you to fix it. If you didn't charge a retainer, you're now doing free work or having an awkward conversation.

My rule now: every project includes 30 days of included fixes, then either a monthly retainer or per-incident billing. I put this in writing before I touch anything. The clients who won't agree to that are the clients who will ghost you the moment something breaks.

## If I were starting today

I'd pick one niche — say, real estate agents or e-commerce stores — and learn the three tools in their stack inside out. Then I'd build one showcase automation for free for a friend's business, record a two-minute Loom walking through it, and use that video as my entire sales pitch. Specificity beats portfolio size. One great demo in the right niche beats twenty generic projects.

The barrier to entry is genuinely low. The barrier to staying in business is handling the maintenance honestly. That's the part most tutorials skip.

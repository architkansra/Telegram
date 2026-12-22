# Automation side hustles

# I Run Three Automation Side Hustles. Here's What Actually Pays.

I started automating other people's boring work as a favor. A friend asked me to move data between two spreadsheets every morning. I wrote a script. He paid me $200 a month to keep it running. That one favor became three separate income streams, and none of them required building a SaaS or finding customers every week.

This is the field guide I wish I had before I started.

## Stream 1: The "Internal Tool" Retainer

Small businesses run on duct tape. A real estate agent copies leads from a web form into a CRM by hand. A gym owner exports class attendance into a billing system every Monday. These tasks take 20 minutes and nobody wants to do them.

I find these by asking one question in local Facebook groups and Slack communities: "What's a task you do every week that you wish a robot could handle?" The replies are gold.

My stack for this is intentionally boring: Python with Playwright or Selenium for browser automation, `requests` for APIs, and cron or GitHub Actions for scheduling. I charge a setup fee of $300–$800 depending on complexity, plus $75–$150 per month for hosting and maintenance. Most clients have been with me for over a year. The monthly fee is small, but five clients at $100 each is $500 a month for code that runs itself.

The trick is scoping. I only automate tasks that are deterministic — if step 4 depends on a human judgment call, I either skip it or build an approval step. Automating judgment leads to unhappy clients and lost retainers.

## Stream 2: Marketplace Automation Scripts

There's a steady market for niche automation on platforms like Upwork and Fiverr. Not "build me an AI app" — that's a trap. I mean things like "download all invoices from my accounting portal as PDFs," "sync my Notion database with Google Sheets," or "monitor a competitor's price list and email me changes."

I productized this. I wrote a template repo with a config file, logging, retry logic, and a simple README. For each gig, I copy the template, swap in the selectors or API calls, and deliver. A typical gig takes 3–6 hours and sells for $150–$400. I also offer a "maintenance" upsell at $25/month, which most clients take because they don't want to touch code.

The honest part: this work is lumpy. Some weeks I get four orders, some weeks zero. It's not a salary. I treat it as a bonus layer on top of the retainers, not as a plan.

## Stream 3: The Paid Integration Listing

This one is slower but compounds. I build a single automation — a connector between two popular tools — and list it as a product. Think "Shopify to Airtable sync" or "Stripe payment alerts to a Discord channel." I host it on a simple server, charge $9/month per user, and let it run.

It took me four months to get ten paying users on my first listing. Growth was flat for weeks, then a Reddit mention doubled it. I'm not going to pretend this is fast money. But unlike client work, it doesn't demand my time once it's built, and the revenue is the most "passive" of the three.

## The Stack I'd Recommend Starting With

- **Zapier / Make** for no-code clients who want to own their automation. Good for simple flows, bad for anything with branching logic or auth quirks.
- **Python + Playwright** for scraping and browser automation. The learning curve is real but the ceiling is high.
- **GitHub Actions or a $5 VPS** for hosting. Don't over-engineer. A cron job on a cheap box has never failed me.
- **Sentry or simple email alerts** for when a script breaks. Silent failures kill trust.

## The One Limitation Nobody Mentions

Automation side hustles rot. APIs change, websites redesign, auth tokens expire. A script I wrote for a client took six hours to fix after the target site added a new login flow. I quoted a flat fee and ate the cost. Now I build a buffer into every retainer quote and I tell clients upfront: "This will break at some point, and when it does, I fix it — that's what the monthly fee covers."

If you're not willing to maintain what you build, this isn't for you. The money is in the maintenance, not the first script.

## Where to Start This Week

Pick one repetitive task you do yourself. Automate it fully. Then ask one person in your network if they'd pay to have the same thing done for them. You'll learn more from that single conversation than from any course on "passive income." The demand is obvious once you start looking — most people are still copying and pasting.

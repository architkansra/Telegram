# Automation side hustles

# I Built a Side Income Automating Other People's Boring Work

I didn't start an automation side hustle because I loved no-code tools. I started because a friend running a small plumbing business complained that he spent two hours every Friday copying leads from a web form into a spreadsheet, then texting his crew. I wrote a three-step Make.com scenario in about forty minutes. He paid me $200 and asked what else I could fix. That was the whole business model: find the boring manual step, replace it with a workflow, charge for the hours I saved someone else.

Here's what's worked, what hasn't, and the honest trade-off nobody mentions.

## What I Actually Sell

I don't sell "automation." I sell the removal of a specific annoying task. Clients don't care about Zapier, n8n, or Make.com — they care that new leads stop falling through the cracks. My menu is small and repeatable:

- **Lead capture to CRM + notification.** Form submission → row in Airtable or Google Sheets → Slack message to the owner → optional email auto-reply. Price: $150–$300 one-time, plus $40/month if I host and maintain it.
- **Invoice follow-up.** Unpaid invoice in Stripe or QuickBooks → wait 7 days → send reminder email → wait another 7 days → send a firmer reminder → notify the owner. Price: $200–$400.
- **Review request flow.** Job marked "complete" in a spreadsheet or CRM → wait 24 hours → send a review link → log the response. Price: $150–$250.
- **Social scheduling repurposing.** New blog post URL → extract title and excerpt → create drafts in Buffer or Later → notify the client. Price: $250–$500 depending on platforms.

I keep the catalog short on purpose. Every new workflow type is a new thing I have to debug at 11 PM when a client's API key expires. Four products, sold repeatedly, is more profitable than fifteen custom builds.

## The Stack I Actually Use

- **Make.com** for most client work. Visual, easy to hand off screenshots, good error handling. I pay for a mid-tier plan and pass the cost through as part of the monthly maintenance fee.
- **n8n** (self-hosted on a small VPS) for clients who want data to stay in their own environment, and for my own internal workflows. Free to run, but I spend more time on upkeep. I charge a premium for n8n builds because of that.
- **Airtable** as a lightweight CRM and logging layer. Clients understand spreadsheets. Airtable is a spreadsheet with superpowers, and that's an easier sell than "a real database."
- **Google Sheets** when the client already lives there and refuses to learn anything new. Half my clients.
- **Stripe** for collecting payments and triggering invoice workflows.
- **Loom** for recording a 3-minute walkthrough of every build. This single habit cut my "how does this work?" support messages by more than half.

I avoid building anything that requires a custom backend. If a workflow needs real code beyond a few lines of JavaScript inside a Make module, I quote it as a separate, larger project or decline it. The side hustle stays profitable only when each build takes under four hours.

## How I Find Clients

Three channels, in order of what's worked:

1. **Upwork, filtered ruthlessly.** I search for "Zapier," "Make," "automation," and "no-code," then filter to fixed-price jobs under $500. I don't bid on enterprise RFPs. I bid on "I need my form to talk to my spreadsheet" jobs. My proposal is always the same shape: one sentence diagnosing their problem, one sentence naming the tool, one sentence with a price and a timeline, then a link to a Loom of a similar build. Response rate is modest, but the jobs that come through are small and fast.

2. **Cold email to local service businesses.** Plumbers, cleaners, landscapers, bookkeepers. I find them on Google Maps, check whether their contact form goes anywhere sensible (most don't), and send a short email: "I noticed your website's quote form doesn't send you a text when someone fills it out. I build that in about an hour for $150. Want to see an example?" I send maybe fifteen of these a week. Two or three reply. One becomes a client.

3. **Asking existing clients for one introduction.** After a successful build, I ask: "Is there one other business owner you'd be comfortable introducing me to?" Not a referral program with discounts. Just the question. About a third of clients say yes, and those introductions convert at a much higher rate than cold outreach because the trust is already transferred.

I don't run ads. I don't post on social media about automation. The work sells itself once someone sees a Loom of their exact problem being solved.

## Pricing and Time

Realistic numbers from my own books:

- Average build: 2–4 hours including client calls.
- Average one-time fee: $200–$350.
- Monthly maintenance retainers: $40–$100 per client, covering hosting, error monitoring, and minor tweaks.
- Active client base that feels sustainable: 8–12 monthly retainers plus 2–4 new builds per month.
- Time invested: roughly 6–10 hours per week, including client communication.

The retainers are where the real money is. A one-time $250 build is nice. Twelve clients paying $60/month is $720

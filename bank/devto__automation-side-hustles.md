# Automation side hustles

# How I Built a $400/Month Automation Side Hustle With No Audience

I didn't start with a newsletter or a Twitter following. I started with a spreadsheet, a Zapier account, and a client who refused to manually copy form submissions into their CRM ever again.

That was the seed. What grew from it is a small but consistent side income I've maintained for roughly two years: about $400 a month across five clients, roughly six hours of work per month once the builds were done. This article is the playbook I wish I'd had on day one.

## What "automation side hustle" actually means

Let me be specific, because the term gets abused. I'm not talking about faceless YouTube channels or "automated dropshipping." I'm talking about building small, boring automations for small businesses and solopreneurs who are drowning in manual data entry.

A typical engagement: a real estate agent collects leads through a website form, then manually types them into a spreadsheet, then manually texts each one. I build a workflow that does all three steps in under a second. I charge $150 to build it and $20/month to maintain and monitor it.

Five of those clients, and you're at $400/month in recurring revenue with about six hours of monthly touch time.

## The tech stack that actually works

After trying too many tools, here's what I settled on:

- **n8n** (self-hosted on a $5/month DigitalOcean droplet) for workflows where clients don't need a GUI and I want unlimited executions.
- **Zapier** for clients who want to see and tweak their own automations. The 750-tasks-per-month tier covers most small clients.
- **Make** (formerly Integromat) when I need complex branching logic or scenario scheduling.
- **Airtable** as the default "database" for clients who outgrow Google Sheets.
- **Twilio** for SMS, **Resend** for transactional email, **OpenAI API** for the occasional classification or summarization step.

I charge more when a client wants me to self-host. The $5 droplet becomes a $15/month line item I pass through.

## How I find clients (the unglamorous truth)

No cold email sequences. No LinkedIn outreach campaigns. Two methods, in order of effectiveness:

**1. Local Facebook groups.** I searched for "small business owners [city name]" and found three active groups. I didn't pitch. I posted a short video showing me automate a Google Form → Slack notification → Google Sheet append in 45 seconds. Three DMs in 24 hours. Two became paying clients.

**2. Upwork, filtered aggressively.** I only bid on jobs with words like "repetitive," "manual," "copy paste," or "every day I have to." I price slightly above the median bid and include a 90-second Loom showing exactly how I'd build it. My conversion rate on those specific bids is around 35%, versus maybe 8% on generic automation jobs.

## The pricing model I landed on

After undercharging for months, I use this structure now:

- **Discovery call:** free, 20 minutes, no exceptions.
- **Build fee:** $100–$300 flat, depending on complexity. Never hourly. Hourly punishes me for being fast.
- **Monthly maintenance:** $15–$30/month per workflow, includes monitoring, error handling, and one small change request per month.
- **Change requests beyond the included one:** $25 each, batched.

The monthly retainer is the whole game. Builds are one-time money. Retainers compound.

## A real workflow I built (numbers included)

One client: a wedding photographer. Every booking inquiry came through her website form. She manually copied name, date, venue, and budget into a spreadsheet, then emailed a pricing PDF, then logged the lead in her studio management tool.

I built this:

1. Webhook from form submission → n8n
2. Parse and validate fields (budget under $2,000 gets a polite decline email automatically)
3. Create record in Airtable with a status column
4. Send personalized pricing PDF via Resend, with the client's name merged in
5. Create a task in her studio tool with a 48-hour follow-up reminder

Total build time: 4 hours. Build fee: $250. Monthly: $25. Her time saved: roughly 45 minutes per inquiry, and she gets about 30 inquiries a month. That's 22.5 hours a month returned to her for $25. The ROI pitch practically writes itself.

## The honest limitation

Here's the trade-off nobody mentions: **you become the single point of failure for a client's business process.** When an API changes its auth flow at 2am, or Zapier has an outage, or a field name in their form changes and breaks the mapping, you get the panicked message. I've had a client's entire lead pipeline stall for six hours because Google quietly renamed a column header in their sheet.

You can mitigate this with monitoring (I use Uptime Kuma pinging webhook endpoints, plus n8n's built-in error workflows that Slack me), but you cannot eliminate it. This is not passive income. It's a small, recurring obligation that requires you to be reachable and competent on demand. If you want truly set-and-forget money, this isn't it.

## Where I'd start if I were beginning now

1. Pick one tool. n8n if you're technical, Zapier if you're not. Don't learn three at once.
2. Automate your own life first: invoice reminders, social cross-posting, expense categorization. You'll hit every edge case as a user before you hit it as a paid builder.
3. Build three portfolio automations on spec for friends or local businesses, free of charge, in exchange for a testimonial and permission to screenshot the workflow.
4. Post one 60-second screen recording of one of those automations in a small business Facebook group. Not a pitch. Just the recording and "happy to explain how if anyone's curious."
5. Charge $150 for the first paid build. Raise prices every third client until someone pushes back.

The ceiling on this is real. I don't think I'll ever clear $2,000/month from it without hiring, and I've chosen not to. But as a side income that teaches you how real businesses actually operate, pays for itself in tooling and education, and occasionally produces a client who refers three more, it's been worth more than the money.

# Automation side hustles

# How I Turned Small Business Chaos Into $400 Automation Gigs

The first automation I ever sold wasn't impressive. A plumber had a Google Sheet where his dispatcher copy-pasted lead info from a contact form, then manually texted the customer a confirmation. Three steps, ten minutes per lead, fifteen leads a day. I replaced it with a Zapier flow that took one afternoon to build. He paid me $350. That was three years ago, and I've since done roughly forty of these for small businesses.

Here's the thing nobody tells you about automation side hustles: the money isn't in complex systems. It's in boring, repetitive, three-step workflows that owners do by hand because they don't know Zapier exists.

## What actually sells

Small businesses don't buy "automation." They buy back their evenings. The gigs that close fast are ones where I can point at a specific painful task and say "I'll make that disappear by Friday."

The patterns I've sold repeatedly:

- **Lead routing**: form submission → CRM entry → owner gets a Slack ping with the lead's phone number formatted as a click-to-call link
- **Invoice chasing**: X days after invoice sent with no payment → automated reminder email → second reminder → owner notification
- **Review requests**: job marked complete in field service software → SMS to customer 24 hours later with Google review link
- **Appointment confirmations**: calendar booking → text reminder 24h before → no-show follow-up
- **Report generation**: weekly data pull from three sources → formatted PDF → email to stakeholders Monday 7am

None of these are technically hard. The value is that I understood which pain points were worth fixing and which were noise.

## The stack I actually use

I keep it deliberately boring:

- **Zapier** for 80% of work. Multi-step Zaps, filters, formatter steps. Pro plan at $29/month. I've found Make.com slightly cheaper for high-volume clients but Zapier's UI wins with non-technical owners who want to peek at what I built.
- **Make.com** when a client needs branching logic or large data volumes. Scenarios with routers and iterators handle things Zapier mangles.
- **Google Sheets + Apps Script** for clients who live in Sheets. I've written scripts that pull from APIs and drop cleaned data into tabs. Zero hosting cost.
- **Python on a $5 VPS** (DigitalOcean droplet) only when nothing else fits. Cron jobs, custom scraping, webhook handlers. I charge 3x for these because of ongoing maintenance.
- **Airtable** as a cheap database + automation layer. Automations built in, views for the client, no SQL needed.

I avoid custom code for simple gigs. Every line of Python I write becomes my maintenance problem later. If Zapier can do it, Zapier does it.

## Finding clients

My pipeline has never been cold email. It's three channels:

1. **Local service businesses** (plumbers, HVAC, landscapers, cleaners). I find them on Google Maps, check their contact form, and look for friction: forms that email a generic inbox, no confirmation messages, manual scheduling. I reach out with a 90-second Loom showing their specific broken flow and a fix. Reply rate around 8%. Close rate on replies around 40%.

2. **Freelance platforms**. Upwork searches for "Zapier," "Make.com," "automation." I bid only on jobs where the client has described a specific workflow, not "automate my business." Those become endless scope debates. Specific jobs close at $300-600.

3. **Referrals from existing clients**. Once I fix one thing, owners ask "what else can you automate?" I do a free 30-minute audit of their processes and usually find two more billable items. This is where most revenue comes from after month three.

## Pricing

I charge flat project fees, never hourly. Clients hate hourly because they can't predict the bill. My tiers:

- **Simple single-flow automation**: $200-350. One trigger, one or two actions, no logic. Two to four hours of work.
- **Multi-step with conditions**: $400-700. Filters, formatting, branching. Half to full day.
- **System build**: $900-1500. Multiple connected flows, Airtable base, documentation, training. Two to three days plus a follow-up session.

I include 30 days of fixes free. After that, support is $75/month retainer or $50 per incident. About a third of clients take the retainer. That recurring revenue is what makes this a real business instead of a string of one-off gigs.

## The honest trade-off

Here's the part that doesn't fit the "passive income" narrative. Automations break. APIs change field names. Zapier has outages. A client updates their form and suddenly every lead stops flowing. I've been woken up at 6am by a panic text because a booking confirmation stopped sending and the owner had three no-shows.

The fix is monitoring. I set up error notifications on every Zap, a weekly test run on each client's flows, and I tell clients upfront: "This will need a checkup every few months. Budget two hours a year." Some still call me at midnight. I charge $100/hour for emergency calls outside business hours, which I state in the contract. That clause alone filters out clients who want free 24/7 support.

If you want truly passive income, this isn't it. It's a low-hours, high-leverage service business. I average 12 billable hours a week and clear roughly $3,200/month. But I'm on call in a real sense, and I've lost weekends to broken integrations before.

## What I'd do differently starting over

I'd niche down immediately. My first year I built automations for everyone: e-commerce stores, coaches, real estate agents, nonprofits. Context-switching between industries ate my time. Now I focus on home services (HVAC, plumbing, landscaping, cleaning

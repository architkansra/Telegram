# Automation side hustles

# Automation Side Hustles: What I Build, Charge, and Maintain

I build small automations for service businesses on the side. Not enterprise workflows—just the repetitive stuff that eats up a few hours every week: moving form submissions into a spreadsheet, sending reminder texts, creating invoices from completed jobs, and syncing calendars across platforms.

The clients are usually solo operators or small teams: cleaning companies, handymen, tutors, photographers, and landscapers. They do not need custom software. They need their existing tools to talk to each other without manual copy-paste.

## The automations that actually sell

I stick to a few repeatable patterns. Each one solves a specific pain point and uses the same toolset.

**Lead intake to calendar.** A website form or Facebook lead ad creates a record in Airtable, sends a Slack notification to the owner, and creates a Google Calendar event. If the client uses Calendly, I route new bookings into the same Airtable base so they have one client list instead of two.

**Invoice and reminder workflow.** A job is marked complete in Airtable. That triggers a draft invoice in QuickBooks or Stripe, sends a payment link by email, and schedules a follow-up text seven days later if the invoice remains unpaid. I have built this exact flow for three different home-service businesses.

**Content cross-posting.** A client publishes a blog post or project photo. The automation pulls it into a buffer and posts to their social accounts with a slight delay. I charge less for this because it is straightforward, but it brings in steady monthly maintenance fees.

## My stack

I do not write custom code for most client work. My standard stack is:

- **Make.com** (formerly Integromat) for multi-step logic. It handles conditional branching better than Zapier for complex handoffs.
- **Zapier** only when the client already pays for it and wants to maintain it themselves.
- **Airtable** as the lightweight database and client dashboard.
- **Google Sheets** for clients who refuse to learn Airtable.
- **Gmail** and **Twilio** for email and SMS triggers.
- **Stripe** or **PayPal** for payment links.

I avoid building on top of platforms with unstable public APIs unless the client specifically requests it and agrees to higher maintenance fees.

## Pricing and scope

I use a two-part model: a flat build fee plus a monthly maintenance retainer.

- **Simple build** (one trigger, two actions, no error handling): $300–$500.
- **Standard build** (3–6 steps, conditional logic, one custom API call): $600–$900.
- **Complex build** (multi-app sync, error handling, client dashboard): $1,000+.
- **Monthly maintenance:** $50–$150 per client, covering monitoring, fixing broken connections, and minor tweaks.

Most builds take me four to ten hours. I scope the work tightly before quoting. If a client asks for "just one more thing" mid-build, I write it into a change order rather than absorbing it.

A typical month looks like eight to twelve active maintenance clients. That covers my tool subscriptions and leaves a few hundred dollars in profit after I account for the time spent on support.

## A concrete example

One client runs a residential cleaning service. Their old process was: customer fills out a website form, owner emails the customer manually, owner adds the job to a paper calendar, owner sends an invoice after the visit.

I replaced it with this flow:

1. Website form submission hits Make.com via webhook.
2. Make creates a client record in Airtable if one does not exist.
3. Make creates a Google Calendar event with the service address and notes.
4. Make sends a confirmation

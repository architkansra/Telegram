# Automation side hustles

# How I Earn From Automation Side Hustles Without a Huge Audience

I don't have a newsletter with fifty thousand readers, and I'm not a "creator." What I do have is a small roster of clients who pay me to make boring work disappear. Most months, that side income lands between $1,200 and $3,400, and it comes from four or five repeating engagements rather than a constant hunt for new projects.

The underlying idea is simple: small businesses and solo operators accumulate manual tasks faster than they can hire for them. They don't need a full-time engineer. They need someone who can listen for twenty minutes, turn the process into a workflow, and charge a fair price for the saved hours.

## The model that actually pays

I sell outcomes, not tools. Nobody wakes up wanting "a Make.com scenario." They want "every new lead from the contact form to land in the CRM with a Slack ping and a follow-up email draft." I quote against the hours saved, not against my hourly rate, and I keep the scope tight enough that I can finish in a weekend.

My rough pricing ladder:

- **$300–$600**: single-trigger, single-action automations (form to sheet, sheet to email, webhook to Slack).
- **$800–$1,500**: multi-step workflows with branching, error handling, and a small dashboard or report.
- **$50–$150/month**: maintenance retainer covering API key rotations, broken-webhook fixes, and minor tweaks.

The retainer is where the income becomes predictable. A client who pays $900 once is nice. A client who pays $900 once and then $75 every month for two years is the actual business.

## Three services I sell repeatedly

**1. Lead intake and routing.** A contractor or agency gets leads from three or four sources (website form, Facebook lead ads, a shared inbox). I consolidate them into one sheet or CRM, deduplicate by email or phone, tag the source, and notify the right person. Build time: 6–10 hours. Charge: $600–$1,100.

**2. Invoice and receipt chasing.** Freelancers and small shops lose money to unpaid invoices because nobody follows up consistently. I build a workflow that watches an accounting tool, sends a polite reminder at day 7, a firmer one at day 14, and creates a task for a human at day 30. Build time: 4–8 hours. Charge: $400–$900.

**3. Reporting that nobody has to assemble.** A weekly or monthly summary pulled from Stripe, Shopify, or a spreadsheet, formatted, and emailed to the owner. Build time: 5–9 hours. Charge: $500–$1,000, plus $60/month if they want it maintained.

## The stack I actually use

I keep the toolset small so I'm not debugging six platforms at once:

- **Make.com** for most client work, because the visual builder makes handoff and explanation easier.
- **n8n** (self-hosted on a small VPS) for clients who want data to stay on their own server or who hit Make's operation limits.
- **Zapier** only when the client already pays for it and the integration is one they recognize.
- **Google Sheets + Apps Script** for lightweight logic that doesn't justify a full automation platform.
- **Airtable** as the "database that non-technical clients can actually edit."
- **Resend or Gmail API** for transactional email, **Slack webhooks** for notifications.

I avoid custom code for the first version whenever possible. A workflow the client can see and tweak in a visual editor is more valuable than a clever Python script they can't touch.

## A concrete build: lead intake in Make

Here's the shape of a typical lead-intake scenario, described as a flow rather than pseudocode:

```
Trigger: Webhook from website form (or scheduled pull from Facebook Lead Ads)
  -> Filter: skip if email is empty
  -> Search Airtable: "Leads" table, match by email
  -> Branch:
       If exists: update record with new source + timestamp
       If not: create record with name, email, phone, source, status="new"
  -> Slack: post to #new-leads with name, source, and Airtable link
  -> Email (Resend): send internal notification to sales owner
  -> On any error: send Slack alert to me with the raw payload
```

The error branch is not optional. The first time a client's automation silently fails for three days, you learn why. I also add a "last run" timestamp field to the Airtable record so the client can see at a glance whether the system is alive.

## How I find clients

I don't run ads and I don't cold-DM at scale. Three channels work for me:

1. **Existing networks, asked specifically.** I message former coworkers and ask: "Who do you know who complains about copy-pasting between tools?" That phrasing gets referrals because it describes a feeling, not a product.
2. **Niche communities.** I hang out where operators talk — small e-commerce forums, agency Slack groups, bookkeeping communities. I answer questions about "how do I move data between X and Y" without pitching. People DM me.
3. **A two-minute Loom audit.** When someone mentions a painful process, I record a short video showing how I'd automate it, with no obligation. Conversion on those is high because the client can see the result before paying.

I aim for

# Automation side hustles

# The Automation Side Hustle That Paid My Rent Before It Paid Me Respect

The first automation I ever sold broke in production within two hours. A client's lead-capture form kept firing duplicate Slack messages because I had wired the webhook to both the form trigger and a scheduled poll. I spent the evening on a call, fixed it, refunded nothing, and learned more in that one failure than in three months of tutorials.

That mistake became the blueprint for a side hustle that now brings in a steady four-figure income. Here is exactly how it works, what I charge, and where it still hurts.

## The work nobody glamorizes

Automation consulting sounds like building robots. In practice, I move data between tools that do not talk to each other natively. A real estate agency wants every new Zillow lead to land in their CRM, trigger a personalized email, and create a follow-up task assigned to the agent on duty. A landscaping company wants invoices from QuickBooks to sync with a Google Sheet the owner actually reads. A therapist wants intake forms to populate a Notion database and send a welcome packet.

None of this requires machine learning. It requires patience, a tolerance for ugly APIs, and the discipline to ask "what happens when this fails?" before shipping.

## The stack I actually use

I keep a deliberately small toolkit so I am not learning new tools mid-project.

- **n8n** (self-hosted on a $5/month VPS) for complex, multi-step workflows with branching logic. It is open source, so I can version workflows in Git and run them on my own server.
- **Make.com** for clients who want a visual builder they can peek at later. Scenarios are easier to hand off than code.
- **Zapier** only when a client already pays for it and refuses to migrate. I price Zapier work higher because task limits punish lazy design.
- **Python with requests and httpx** for anything needing custom parsing, pagination, or retry logic. I package these as small FastAPI services or cron jobs.
- **Airtable, Notion, Google Sheets** as the "database" layer clients already understand.

I avoid building custom frontends. If a client needs a UI, I hand them a form builder and wire the backend.

## A real build, start to finish

Last quarter, a property manager with 140 units wanted automated rent-reminder texts and a dashboard of delinquencies. Scope:

1. Pull open invoices from their accounting tool via its REST API every morning.
2. Filter for invoices 3, 7, and 14 days past due.
3. Send templated SMS through Twilio, logging each send.
4. Write a summary row to Airtable with tenant, amount, days late, and SMS status.
5. Slack the manager a digest at 9 a.m.

Build time: about 11 hours across two evenings. Most of that was mapping fields and testing edge cases like partial payments and tenants with multiple units. The actual code was under 200 lines of Python plus an n8n wrapper for retries.

Price: $650 flat. Maintenance retainer: $75/month for monitoring and one revision cycle. The client values the retainer because when the accounting tool changed an endpoint, I caught it before they noticed.

## Pricing that survives pushback

My rates evolved through painful undercharging. Current structure:

- **Simple, single-trigger automation** (form to email plus CRM): $150-$250.
- **Multi-step workflow with error handling and logging**: $400-$900.
- **Integration requiring custom API work or pagination**: $900-$2,500.
- **Monthly maintenance**: $50-$300 depending on criticality and included revisions.

I quote flat fees, never hourly, because clients fixate on hours. I always include a written scope with explicit out-of-scope examples. The phrase that saves me most often: "If the source system changes its data format, that is a new project, not a bug fix."

## Finding clients without cold outreach theater

I do not scrape LinkedIn or send 50

# Automation side hustles

# How I Built an Automation Side Hustle That Pays for Itself in Two Weekends

I'm not a founder. I'm a backend engineer with a full-time job and a mortgage. About three years ago I needed a second income stream that didn't eat my evenings, so I stopped looking for "side hustle ideas" and started selling the thing I already did every day: making boring software talk to other boring software.

This is the playbook I wish someone had handed me. It's not glamorous. It is repeatable.

## What I actually sell

Small businesses don't want "automation." They want their Monday morning to stop eating their weekend. Concretely, I sell three packages:

1. **Lead routing** — form submission → dedupe against existing CRM → Slack ping to the right rep → calendar hold. Price: $400–$700 one-time.
2. **Invoice reconciliation** — Stripe webhook → match to QuickBooks invoice → flag mismatches → daily digest email. Price: $600–$900.
3. **Reporting glue** — pull from 3-4 APIs, normalize, write to a Google Sheet, email a summary. Price: $300–$500.

Notice what's missing: anything that requires a custom backend. I refuse those. The moment a client asks for "a small app," I either scope it down to a no-code flow or pass.

## The stack I standardized on

I tried five tools before settling. Here's what stuck:

- **Make** (formerly Integromat) as the primary engine. Cheaper than Zapier at volume, better branching, easier to debug with its execution history.
- **Zapier** only when a client already pays for it and wants me to work inside their account.
- **Airtable** as the lightweight database when a client has no CRM.
- **Google Apps Script** for anything Make can't reach (custom parsing, weird auth).
- **n8n self-hosted** on a $5 VPS for one client who had strict data-residency requirements.

The discipline: pick one tool per client, not per task. Context switching between platforms is where hours disappear.

## How I find clients (without cold outreach)

I don't cold email. I tried. Reply rate was under 1%. What worked:

- **Niche down to one industry.** I picked independent insurance agencies after talking to one at a family gathering. Same pain everywhere: leads from five sources, no single source of truth.
- **A free 30-minute audit.** I ask for read access to their lead forms and CRM. I record a Loom showing the three places leads fall through the cracks. That video converts at roughly 40%.
- **One case study with numbers.** "Agency X was losing ~12 leads/week to manual entry. After automation, recovered 9 in the first month." One paragraph. One screenshot. That's the whole landing page.

I charge for the audit now ($99, credited toward the build). Charging filters out tire-kickers without killing conversion.

## Pricing that doesn't punish me

My early mistake: pricing per hour. Clients would ask "why is this taking so long?" and I'd feel guilty billing for debugging.

I switched to **fixed scope, fixed price, with a written list of what's NOT included.** The "not included" list is longer than the "included" list. Examples:

- Not included: fixing their source data quality.
- Not included: training their staff beyond one 45-minute handoff call.
- Not included: changes to third-party APIs after delivery (Make bills me per operation; if Zapier adds a task, that's their cost, not mine).

I also charge **$75/month for monitoring** — I get alerted if a scenario fails more than 3 times in 24 hours, and I fix it. Most months that's zero work. One bad month I spent six hours on a broken OAuth refresh. The retainer paid for itself and then some.

## The honest limitation

Here's the trade-off nobody puts in the LinkedIn posts: **you are selling dependency on platforms you don't control.** Make changes pricing. Zapier deprecates a trigger. A client's CRM updates its API and your scenario silently fails for eleven days before anyone notices.

I've lost two clients to platform price hikes I couldn't absorb into a fixed retainer. The mitigation is boring: quarterly "health check" calls where I re-run every scenario manually and review each platform's changelog. It's the least favorite part of the work, and skipping it is how side hustles turn into support tickets at 11pm.

## A realistic timeline

- Weekends 1–2: build your own demo scenario in your own Make account. Use public APIs (weather, GitHub). Learn error handling and retries the hard way.
- Weekend 3: find one real (even unpaid) client. Build it with them watching. The point is the case study, not the money.
- Month 2: niche, audit offer, first three paying clients.
- Month 4–6: retainer base covers the monitoring. You're now selective about new builds.

I'm at roughly 11 active retainers and 2–3 builds per month. It's not passive income. It's a second job with better hours and no commute. If that's what you want, the path is short and the tools are cheap. If you want passive income, this isn't it — and that's the honest part.

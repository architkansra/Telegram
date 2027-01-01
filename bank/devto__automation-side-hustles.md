# Automation side hustles

# Automation Side Hustles: The Stack I Use and the Numbers Behind It

I built my first automation side hustle because I was tired of copying data between a Google Sheet and a CRM by hand. The first client paid me $300 to set it up, and I spent about four hours on the work. That ratio stuck with me, so I turned it into a repeatable service.

Here is how I run it, what I charge, and where it falls short.

## The services I actually sell

I do not sell "automation" as a vague concept. I sell specific outcomes:

- Lead intake: website form submissions routed into a spreadsheet, enriched with public data, and logged in a CRM.
- Invoice reminders: overdue Stripe customers get a polite email sequence, then a Slack alert to me if they do not respond within three days.
- Content reposting: a new blog post or video triggers a draft in Buffer and a notification in a team channel.

Each of these solves one boring task that a business owner was doing manually every week.

## My tool stack

I keep the stack small so I do not spend my billable hours learning new software.

- **Make.com** for multi-step workflows (scenarios). Cost: about $9 per month for the plan I use.
- **Zapier** for simple one-to-one connections when a client already has it. Cost: about $29 per month for the starter plan.
- **Airtable** as the database layer for client records. Free tier works for most small setups.
- **Google Sheets** when the client wants something they can edit themselves.
- **Gmail** and **Slack** for notifications.
- **Stripe** for invoicing clients and receiving payments.

My total software overhead runs roughly $38 to $40 per month before I add any client-specific tools.

## A concrete example: client onboarding

One of my standard setups works like this:

1. A new row is added to an Airtable base when a client signs a contract.
2. Make.com watches that base. When a new row appears, it creates a folder in Google Drive named after the client.
3. It sends a welcome email through Gmail using a template with the client’s name and onboarding link.
4. It adds the client to a Stripe customer list so recurring billing can start.
5. It posts a message to a Slack channel: "New client onboarded: [Name]."

I built this in about three hours. I charge $450 for the setup and $75 per month for maintenance and monitoring.

## How I price the work

Setup fees range from $250 to $700 depending on how many apps are involved and whether I need to write custom JavaScript in Make.com. Maintenance is usually $50 to $150 per month. I price maintenance as a retainer because automations break when an app changes its API or when a client adds a new field to a form.

If I do three setups and two retainers in a month, that looks like:

- Setups: 3 × $450 = $1,350
- Retainers: 2 × $100 = $200
- Software costs: $40
- Net before tax: about $1,510

That is active income, not passive income. I still have to talk to clients, test scenarios, and fix broken connections.

## Finding clients

I do not run ads. I get work through three channels:

1. Referrals from previous clients who tell other business owners about the time I saved them.
2. Cold emails to agencies that do design or copywriting but do not offer technical setup. I attach a two-minute Loom video showing a manual task they probably do and how I

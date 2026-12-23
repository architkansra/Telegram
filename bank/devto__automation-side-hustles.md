# Automation side hustles

# The Automation Side Hustle That Actually Pays: Building Workflows for Small Businesses

I make between $800 and $2,400 a month building automations for small businesses, and I do it in roughly six hours a week. The pitch to clients is simple: I connect the tools they already use so data stops falling through the cracks. The pitch to myself is simpler: I charge for outcomes, not hours, and most of the work is reusable.

This is not a "passive income" post. There is no passive part. But the ratio of effort to money is genuinely good once you have a small library of templates, and the learning curve is flatter than people assume.

## What the work actually looks like

A typical engagement: a real estate agent uses a form on their website, a CRM (usually HubSpot free tier or Pipedrive), Google Calendar, and a Mailchimp list. Every time a lead fills out the form, someone manually copies data into the CRM, sends a welcome email, and books a showing. That is three manual steps per lead, and leads come in at odd hours.

My deliverable is a single workflow: form submission → CRM contact created → tagged welcome email sent → calendar invite created with the agent as organizer → Slack notification to the agent's phone. Built in Make.com, documented in a Loom video, handed off with a one-page SOP.

I charge $450 to $900 for a workflow like that depending on the number of branches and edge cases. The build takes me two to four hours. The client saves an estimated eight to twelve hours a month of admin time. That is a clean trade for everyone.

## The stack I actually use

I have tried most of the platforms. Here is what stayed.

**Make.com** is my default. The visual canvas maps cleanly to how I think about data flow, the HTTP module means I can connect anything with an API, and the error handling (routers with filters, retry, fallback paths) is good enough that I trust it for client work. Pricing: the free tier gives you 1,000 operations per month, which is enough to prototype. A $9/month Core plan covers most small clients, and I usually bill the client for their own subscription so it is their account, not mine.

**n8n** is my pick when a client wants self-hosting or has compliance concerns. It is open source, runs on a $6/month VPS, and has no per-operation pricing. The trade-off is that you are responsible for uptime, backups, and updates. I only offer this to clients who have someone technical enough to restart a container at 2 a.m., or who are willing to pay me a small monthly retainer to manage it.

**Zapier** I use reluctantly. It is the most expensive per operation and the least flexible for complex branching, but it has the widest integration library and most non-technical clients have heard of it. I will build in Zapier when the client specifically requests it or when an integration only exists there. I do not offer it as a default.

**Browser automation** is the underused category. Tools like Playwright or Browserless let you automate tasks where no API exists: pulling a daily report from a portal, downloading invoices from a vendor site, scraping a directory. I charge a premium for these because they are brittle. A portal redesign breaks the script. I tell clients this upfront and price accordingly, usually $150 to $300 per month for maintenance on top of the build fee.

## How I find clients

Three channels, in order of how much they produce.

**Local business networks.** I am not a natural networker, but I joined one industry association (real estate) and one general small-business group. I did not pitch. I showed up, asked what software people used, and mentioned once that I connected tools for a living. Two clients came from that in the first quarter, both through referrals from the first one. Real estate, legal, and accounting practices are good targets because they have repetitive intake and document workflows and they already pay for software.

**Upwork and Contra.** I run a profile with a narrow niche ("Make.com and Zapier integrations for small businesses"). I send maybe five proposals a week, each one referencing a specific detail from the job post. Conversion is low, maybe one in fifteen, but the work is steady enough to fill gaps. I turn down jobs that are really just "fix my broken Zap" for $40. They consume the same diagnostic time as a $400 build.

**Content.** I write short posts on LinkedIn showing a before-and-after workflow diagram. No calls to action beyond "DM me if this sounds familiar." It produces maybe one inbound inquiry a month. Low volume, but inbound leads close at a much higher rate because they have already decided they want help.

## Pricing rules I learned the hard way

**Charge per workflow, not per hour.** Hourly billing punishes you for getting faster. A build that took me four hours six months ago takes me ninety minutes now. If I bill hourly, my effective rate drops as I improve. I price the outcome.

**Scope in writing, every time.** "Connect form to CRM" is not a scope. "On form submission, create or update contact in HubSpot with fields X, Y, Z; add to list 'New Leads'; send email template A; create calendar event with organizer as agent; notify via Slack channel #leads. Excludes: deduplication logic beyond email match, custom field mapping beyond the three listed." That is a scope. I had one project balloon from $600 to unpaid overtime because "connect form to CRM" apparently included migrating 4,000 historical records.

**Maintenance is separate.** I offer a $75 to $150 per month retainer for monitoring, fixing broken connections when APIs change, and small tweaks. About 60 percent of clients take it. The ones who do not call me when something breaks, and I charge a flat $120 "emergency reconnection" fee, which is high enough that the retainer looks cheap in retrospect. That is deliberate.

**Do not discount for "exposure."** One client offered to introduce me to their network in exchange for a discount. I gave 15 percent off. The introductions produced zero leads and the client was also the most demanding about revisions. I no longer discount for anything except a multi-workflow bundle, and even then only 10 percent.

## The honest limitation

Here is the part most articles skip. Automation work has a shelf life problem. The workflows I build are not permanent assets for the client; they are dependencies on third-party APIs and platforms that change without warning. HubSpot rewrote their API in 2023 and several of my client workflows broke. Stripe changed a webhook payload format and a payment-confirmation flow silently stopped triggering. I spent a week in unpaid repair

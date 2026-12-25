# Automation side hustles

# How I Turned a Free Saturday into a $400/Month Automation Retainer

I didn't plan to start a side hustle in automation. I just got tired of watching my partner copy data between a Google Sheet and a QuickBooks invoice by hand every Monday morning. I built a Zapier flow in twenty minutes, showed her, and she said: "Can you do this for my boss's business too?"

That was the first client. Within six months I had four more, and I now charge between $150 and $800 per month per client for maintenance and small expansions. The work takes me roughly four to six hours a week. This article is what I wish someone had told me before I started — the unglamorous mechanics of selling automation as a service.

## What I Actually Sell

I am not selling "AI" or "digital transformation." I sell the removal of one specific repetitive task. Every engagement starts the same way: I ask the owner to screen-record thirty minutes of their workday and send me the file. I watch it on 1.5x speed and look for the moments where they sigh.

The most common gigs I've built:

- **Lead capture to CRM sync** — form submissions on a landing page parsed, deduplicated, and written into HubSpot or Pipedrive with a Slack notification. Typical price: $300 one-time setup plus $75/month.
- **Invoice generation** — a Google Form filled by a field technician triggers a branded PDF invoice in PandaDoc or HelloSign and logs a row in QuickBooks. $500 setup, $100/month.
- **Inventory threshold alerts** — a Shopify store monitored via API; when stock drops below a set number, a reorder email goes to the supplier and a Slack message to the owner. $400 setup, $50/month.
- **Weekly report aggregation** — pull metrics from Stripe, Google Analytics, and a helpdesk into one Notion page every Monday at 7am. $350 setup, $120/month.

The monthly fee is not for "support." It is for the fact that the integration will break — an API version changes, a password expires, a field gets renamed. Clients pay because they do not want to learn what a webhook is.

## The Stack I Actually Use

I keep the tool list short on purpose. Fewer tools means fewer failure modes I have to debug at 11pm.

- **Make (formerly Integromat)** for anything with branching logic or data transformation. It is cheaper than Zapier at scale and the visual editor makes it easier to hand off to a client if they ever want to learn it.
- **n8n** when a client has data residency requirements or wants to self-host. I run a $6/month Hetzner VPS with n8n installed via Docker. Three clients use this setup.
- **Zapier** only when the client already has an account and refuses to migrate. It is the most expensive option and I pass that cost through.
- **Python with `requests` and `schedule`** for anything too custom for a no-code tool — a client once needed to scrape a legacy supplier portal that had no API. That script took me a weekend and I charged $900.
- **Google Sheets** as the universal fallback. When everything else fails, a sheet with a script attached still runs. Half my clients never see the sheet; it is just the glue underneath.

I stopped using IFTTT entirely. It is fine for home automation and I have never successfully built a business-critical flow on it.

## How I Find Clients

I do not run ads and I do not cold email. Both of those have worked for other people; they just did not work for me. What works is being the person in a room who says "I can automate that."

Concretely:

1. **Local business meetups.** I attend one per month. I bring a printed one-page case study of a real flow I built (with the client's name removed). Three of my four longest-running clients came from a single meetup.
2. **Upwork, but only for the first two gigs.** I took two small fixed-price jobs at $150 each to get reviews, then raised my rate and stopped taking hourly work. I have not bid on a job in over a year.
3. **Referrals with a kickback.** I give referring clients one month free for every new client they send. This has produced two clients. It is not a flood, but it is zero-effort after the first setup.
4. **LinkedIn, occasionally.** I post a short screen recording of an automation working, with no commentary beyond "built this for a client." No engagement-bait, no carousels. One post generated three inbound messages last year.

The realistic timeline: expect two to three months before the first paying client, and another three before you can call it a reliable income stream. If you need money next month, this is the wrong hustle.

## Pricing and Scoping

My biggest early mistake was charging by the hour. Clients would ask "how long will this take?" and I would say "four hours" and they would hear "cheap." Now I price by value. A flow that saves someone eight hours a week is worth far more than four hours of my time at $80/hour.

My current structure:

- **Discovery call: free, thirty minutes, on Zoom.** I ask them to walk me through the task. If I cannot clearly describe the trigger, the actions, and the output in one sentence, I decline the project.
- **Fixed setup fee**, quoted after the call. I almost always quote 1.5x what I think it will take me, because there is always a surprise field or a rate limit I did not account for.
- **Monthly retainer**, billed on the first of the month through Stripe. I do not do annual contracts. If the flow stops being useful, they should stop paying.
- **Change requests** are quoted separately. A client once asked me to "just add one more column" which turned into a three-hour data model rework. I now say yes to changes only with a written quote first.

I keep a running document of every client's flows, credentials location, and known failure modes. When I get hit by a bus, someone could pick this up. That document has also saved me twice when I forgot why I built something a certain way.

## The Honest Limitation

Here

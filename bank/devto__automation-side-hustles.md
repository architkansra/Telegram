# Automation side hustles

# I Make $1,200/Month Building Tiny Automations for Small Businesses

I want to be honest about the ceiling before I tell you the story: this is not a business you scale to six figures. It is a reliable, low-stress side income that fits in about six hours a week, and it took me three months to land the first paying client. If that trade-off sounds acceptable, keep reading.

## What the work actually looks like

I build small automations for local businesses. Not enterprise data pipelines. Not AI agents. Things like: when a new lead fills out a form on a plumber's website, the lead gets added to a Google Sheet, a text goes out to the owner, and a follow-up email fires three days later if nobody replied. That kind of thing.

The typical job takes me four to eight hours to build and test. I charge between $300 and $700 per build, plus $40 to $90 per month in maintenance. Most clients have two or three automations running by the end of our first engagement, so the recurring side compounds quickly.

## My tool stack

I deliberately keep this simple so I am never learning a new tool on a client's clock.

- **Make.com** for most workflows. The visual builder is fast, and the error logs are readable enough that I can debug without guessing.
- **n8n** when a client wants self-hosting or when I need custom code nodes. I run it on a $12/month VPS.
- **Zapier** only when the client already has an account and wants to own it. I charge a small premium for the slower builder.
- **Airtable** as the lightweight database for clients who have outgrown spreadsheets but are not ready for a real one.
- **Twilio** for SMS, **Resend** for transactional email, **Cal.com** for booking handoffs.

I stopped using Google Apps Script for client work. It was free, but every breaking change became my problem, and the client could not see what was running.

## How I got the first client

I did not cold-email. I walked into three local service businesses with a one-page printout: a screenshot of a Make scenario I had built for my own freelance pipeline, plus a sentence describing what it did. "When someone fills out my contact form, I get a Slack message, they get a confirmation email, and a row appears in my tracker. Built in an afternoon."

Two of the three owners did not care. The third, a residential cleaning company, asked how much. I quoted $400 for two automations. She said yes on the spot because she had been losing leads to a competitor who replied faster.

That first build took me eleven hours because I had never connected Twilio before. I did not charge for the overrun. I consider that my tuition.

## The honest workflow

For a typical new client, here is how a project runs.

1. A 30-minute call. I ask them to walk me through what happens after a customer reaches out. I record it with their permission.
2. I write a one-page spec: triggers, actions, where data lives, what "done" looks like. The client signs off before I touch anything.
3. I build in a separate Make folder, test with fake data, then test with one real lead while the client watches.
4. I hand over a Loom walkthrough and a written runbook titled "What to do when something breaks."
5. We agree on a monthly check-in where I review error logs.

The runbook matters more than the automation. Half my value is that someone competent is watching the thing.

## Pricing and what I actually earn

I price by outcome, not by hour. A lead-capture automation that saves a business owner 30 minutes a day and stops lost inquiries is worth $500 to them even if it took me four hours.

Current book of business: seven active clients, three on monthly maintenance only. Roughly $1,200 per month recurring, plus one or two new builds most months. I turn down work that requires me to be on call, and I turn down anything touching payments or medical records.

## How I find clients now

The cleaning company referred two other service businesses. After that, I started a simple habit: every business I patronize where I see a manual process, I ask the owner one question. "How does that piece of paper get into your computer?" If they laugh or sigh, there is a sale there. I leave a card. About one in ten turns into a conversation, and about one in three of those turns into a project.

I do not run ads. I do not have a portfolio website beyond a single page. Word of mouth carries this.

## The limitation I promised you

Here is the trade-off. This work is invisible when it is working. Clients do not thank you for automations that run silently. They do thank you when one breaks at 9 PM on a Saturday, and they expect you to fix it then, even if your agreement says business hours. I have lost two clients because I did not set that boundary firmly enough early on.

The other limitation is concentration risk. Seven clients is a small book. If two leave in the same month, my income drops by a third. I keep a two-month reserve specifically for this reason, and I treat the maintenance retainers as the real product, not the builds.

## If you want to start

Pick one tool. Build an automation for your own life first, something you actually use daily, so you feel the pain of maintaining it. Then offer to build one for a business you already use and like, at a discount, in exchange for a testimonial. Do not start with cold outreach or a website. Start with one real, working thing and one real, happy person.

That is the whole playbook. It is unglamorous and it works.

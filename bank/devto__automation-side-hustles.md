# Automation side hustles

# How I Turned Repetitive Tasks Into a $1,200/Month Automation Side Hustle

I didn't start an automation side hustle on purpose. I started because I was annoyed.

Two years ago I was freelancing as a data entry contractor, manually copying rows from client emails into Google Sheets. One client had me spend roughly six hours a week just moving data around. I kept thinking: this is a computer's job, not a person's.

So I built a tiny Python script with `pandas` and `imaplib` that read incoming emails, parsed the relevant fields, and wrote to a sheet. It took me a weekend. It saved my client about five hours a week. When I showed it to her, she asked if I could build the same thing for her sister's real estate business.

That was the moment. I realized the side hustle wasn't "coding for clients." It was selling time back to small business owners who didn't know automation existed.

## What I Actually Sell

I sell three things, in this order of frequency:

1. **One-off Zapier/Make workflows** ($150–$400 each). Things like "when a Calendly booking happens, create a row in Airtable, send a Slack message, and add a contact to Mailchimp." Most clients have 3–5 of these running manually and don't realize they can be chained.
2. **Custom Python scripts** ($300–$800). For anything Zapier can't handle: scraping a supplier's portal, reconciling two CSV exports, transforming messy PDF invoices. I write these as standalone scripts they run on a schedule via cron or a cheap VPS.
3. **Monthly maintenance retainers** ($75–$200/month). APIs change, rate limits bite, clients add new fields. I learned early that "set it and forget it" is a lie. I charge for keeping things alive.

My current mix is roughly 60% one-off builds, 30% Python scripts, 10% retainers, and it nets around $1,200/month working about 8–10 hours a week on top of my day job.

## The Stack I Actually Use

I'm not tool-loyal. I pick whatever gets the job done fastest and is cheapest for the client to maintain after I'm gone.

- **Make (formerly Integromat)** for visual workflows. I prefer it over Zapier for anything with branching logic because the router module is clearer. Zapier is still better for clients who want to tweak things themselves.
- **n8n** (self-hosted on a $5/month Hetzner box) when privacy matters or when a client processes more than ~10,000 operations/month and Zapier's pricing would hurt them.
- **Python** with `requests`, `pandas`, `beautifulsoup4`, and `pdfplumber`. `pdfplumber` specifically has saved me hours on invoice extraction jobs.
- **Airtable** as the "database" for non-technical clients. It's not a real database and I tell them that, but it's the one they can actually open and understand.
- **Render or Railway** for hosting small scheduled scripts. Both have generous free tiers for cron jobs.

I deliberately avoid AWS for this work. The learning curve isn't worth it for a side hustle, and clients can't maintain it. Boring and simple wins.

## How I Find Clients

No cold outreach, no LinkedIn hustle. My pipeline is entirely referrals from three sources:

- **Existing freelance clients.** Every data entry or admin task I do, I ask "how often does this happen?" If the answer is "every week," I pitch automation as a one-time cost that pays for itself in two months.
- **Accountants and bookkeepers.** They sit on mountains of repetitive reconciliation work. One bookkeeper I helped now refers me to her entire client list. I give her 10% of the first project fee as a thank-you.
- **Local Facebook groups for small business owners.** Not to pitch. I just answer questions about spreadsheets and tools. People DM me. This took six months to pay off but now it's my steadiest source.

I don't run ads. I don't have a portfolio site. My "portfolio" is a Notion page with three anonymized case studies and a Calendly link.

## A Concrete Example

A landscaping company owner was manually texting appointment reminders every morning. He copy-pasted from a Google Sheet, sent ~40 texts, and it took him 45 minutes daily.

I built: a Make scenario triggered by a daily schedule, reading rows where `status = confirmed` and `date = tomorrow`, sending each via a Twilio module, and updating the sheet row to `reminder_sent`. Total build time: 2 hours. Cost to client: $250. He got back ~5 hours a week. He referred me to two other contractors within a month.

That's the whole game: find the thing a human is doing that a machine should be doing, price it so the payback period is under 60 days, and make it boring enough that it doesn't break.

## The Honest Limitation

Here's what I don't love about this hustle: **you are selling fragile systems.** APIs change without warning. Zapier deprecates modules. Clients install browser extensions that break your scrapers. A workflow that worked perfectly for eight months will suddenly stop at 2 AM on a Tuesday, and the client will email you annoyed.

I handle this three ways. First, I write every workflow with explicit error handling and a notification to me on failure, not to the client. Second, I'm selective about what I build—if a process is mission-critical (payroll, invoicing), I either refuse or charge a premium with a written SLA. Third, I keep my retainer pool small enough that I can actually respond within 24 hours without burning out.

The money is real, but it's maintenance-heavy money. If you want truly passive income, this isn't it. If you want a side hustle where your skills compound and referrals do the marketing, it's one of the better ones I've found.

## If You Want to Start

1. Pick one repetitive task in your own life or job. Automate it for yourself first. You need a working demo, not a pitch deck.
2. Find one person (friend, family business, coworker) who has a worse version of that task. Build it free. Get a testimonial and a referral.
3. Price your next three builds at $150–$300 flat, regardless of hours. You're buying case studies, not optimizing margin.
4. Only raise prices after you have five paying clients and a backlog.
5. Set up error alerts from day one. Future-you will thank present-you.

The best automation side hustle isn

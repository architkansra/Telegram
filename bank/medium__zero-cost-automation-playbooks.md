# Zero-cost automation playbooks

# I Built a Zero-Cost Automation Stack That Runs My Entire Side Business

When I started automating work for my side business, I had two constraints: no budget for SaaS subscriptions, and no tolerance for tools that required a credit card "just to try." What follows is the exact stack I ended up with after six months of testing, deleting, and replacing pieces. Total monthly cost: zero. Total hours saved per week: roughly twelve.

## The Philosophy Before the Tools

The biggest mistake I made early on was automating tasks before I understood them. I spent three weeks building a Zapier flow that moved data between a form and a spreadsheet, only to realize I could have solved the whole thing with a single Google Apps Script in an afternoon. The lesson: automate the boring repetition, not the thinking.

My rule now is simple. If a task takes under two minutes and happens fewer than five times a week, I do it manually. Automation has setup cost. If the math doesn't favor it, skip it.

## The Stack

Here's what I actually run, in order of how much value each piece delivers.

### 1. Make.com (Free Tier) as the Router

Make.com's free tier gives 1,000 operations per month. That sounds small until you realize most small workflows use one to three operations per run. My lead-capture workflow uses two: one to receive the webhook, one to append a row to Google Sheets. At roughly forty leads per month, I use eighty operations. Plenty of headroom.

I switched from Zapier specifically for this. Zapier's free tier caps at one hundred tasks per month, which I blew through in four days. Make also lets you see the data visually between modules, which matters when you're debugging at eleven at night.

One caveat: Make's free tier runs scenarios at fifteen-minute intervals minimum. If you need real-time triggers, you'll either pay or accept the delay. For lead capture, fifteen minutes is fine.

### 2. Google Apps Script for Anything Sheets-Related

Apps Script is the most underrated free tool on the internet. It runs inside Google Sheets, Docs, and Forms, and it's just JavaScript. I use it for three things:

- Auto-sending a templated email when a new row appears in my order sheet. The script triggers on form submission, reads the row, fills a template, and sends via GmailApp. Takes about fifteen lines.
- Nightly cleanup of duplicate entries in my CRM sheet. A time-driven trigger runs at 2 AM, dedupes by email address, and logs the count to a separate tab.
- Generating a weekly summary email to myself listing open invoices. This is the one that saves me the most time. Before it, I'd manually scan the sheet every Friday. Now I just read the email.

The honest limitation here: Apps Script has a six-minute execution timeout. If your script does heavy computation or processes thousands of rows, it will die mid-run. I chunk large operations into batches of fifty rows and use a continuation token pattern. It adds complexity but works.

### 3. Notion as the Knowledge Layer

I use Notion's free personal plan as my single source of truth. Every automation I build gets a page with three sections: what it does, how to turn it off, and what broke last time. That third section is the one that matters. When an automation fails at 2 AM and I'm groggy, I don't want to reverse-engineer my own logic.

Notion's API is also free and pairs well with Make.com. I have one workflow that creates a Notion page whenever a new client fills out my intake form. The page includes their details, a checklist of onboarding steps, and a linked database entry. It replaced about twenty minutes of manual setup per client.

### 4. Cloudflare Workers for Webhook Routing

This is the piece most people skip, and it's the one that makes everything else work smoothly. Cloudflare Workers' free tier allows 100,000 requests per day. I use a single worker as a router: it receives webhooks from various sources, validates a shared secret, and forwards clean payloads to Make.com or Apps Script.

Why not send webhooks directly? Because most form tools send messy, inconsistent payloads. The worker normalizes everything into a standard JSON shape before downstream tools see it. It also logs every request to a Cloudflare KV store (free tier: 100,000 reads and 1,000 writes per day), which means I can debug failed automations by checking the log.

The limitation: Workers run on V8 isolates, not Node.js. If you're used to npm packages, you'll need to find lightweight alternatives or bundle carefully. I rewrote one script three times before finding a parser that worked within the size limits.

### 5. Cal.com for Scheduling

Cal.com's free tier handles booking pages, confirmations, and reminders. I replaced Calendly with it after Calendly reduced their free plan to one active event type. Cal.com gives unlimited event types on the free tier.

The useful automation angle: Cal.com fires webhooks on booking creation, cancellation, and rescheduling. I route these through my Cloudflare Worker into Make.com, which then creates a Notion page for the meeting and adds a row to my revenue-tracking sheet. Zero manual data entry for bookings.

## The Playbook Structure

I keep all my automations documented in a single Notion database with these columns:

- **Name**: Short label, like "Lead Capture to Sheet"
- **Trigger**: What starts it
- **Steps**: Numbered list of what happens
- **Owner**: Which tool owns each step
- **Failure mode**: What breaks and how I'll notice
- **Last tested**: Date I last confirmed it works

That last column is the one I'm worst at updating. I now set a monthly calendar reminder to test every active automation. Roughly one in four has some silent failure each month—a changed API field, an expired token, a renamed sheet column. Catching these during a scheduled test beats discovering them when a client complains.

## The Honest Trade-Off

Zero-cost automation is not free. It costs time instead of money. Every tool I've listed has limits that paid tools don't: rate caps, execution timeouts, manual re-authentication when tokens expire, and no customer support when something breaks. I spend roughly two hours per month maintaining this stack. A paid alternative like Zapier plus Calendly plus Notion Pro would cost around sixty dollars monthly and save me most of that maintenance time.

For where I am right now, the trade is worth it. The constraints forced me to learn how these systems actually work, and that knowledge is more valuable than the time it cost. But if my business grows past a certain point, I'll buy the convenience without guilt. The goal was never to avoid spending money forever. It was to prove the system

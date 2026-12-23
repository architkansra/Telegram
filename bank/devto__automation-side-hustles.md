# Automation side hustles

# How I Built a $300/Month Automation Side Hustle in 6 Weeks

I'm not a full-time developer. I have a day job in marketing operations, and six months ago I started automating small, boring tasks for local businesses. It now brings in roughly $300 a month with about four hours of actual work per week. Here's exactly how I did it.

## The Idea: Nobody Wants to Do Data Entry

Every small business has a version of the same problem. Someone fills out a contact form on a website, and then someone else has to copy that information into a spreadsheet, send a welcome email, and create a task in their project tool. It takes five minutes per lead. With twenty leads a week, that's over an hour of tedious work.

Most owners don't know this can be automated. They just keep doing it.

I started by offering to automate one process for free for a local accounting firm. Their contact form submissions were being manually logged into a Google Sheet and then entered into their CRM. I built a workflow in Make.com that did all three steps automatically: form submission, sheet append, CRM entry, plus a Slack notification to the person handling new clients.

It took me about three hours to build and test. After that, I showed the owner what I'd done and asked if they'd pay $75 a month to keep it running. They said yes immediately.

## The Stack I Actually Use

I keep things deliberately simple. My core tools:

- **Make.com** — my primary automation platform. I pay $9/month for the Core plan. The visual builder is intuitive, and I can debug failed runs easily.
- **n8n** — self-hosted on a $5/month Hetzner VPS. I use this for more complex workflows or when clients need data to stay on their own infrastructure.
- **Google Sheets / Airtable** — as lightweight databases. Most small businesses already use Sheets, so it's zero friction.
- **Zapier** — only when a client insists on it. It's more expensive and less flexible, but some clients already have accounts.

I don't use any coding framework. I know some JavaScript and Python, but for 90% of what small businesses need, visual automation tools handle it without code.

## How I Find Clients

I started with cold email, but that was exhausting and low-conversion. What actually works is much simpler.

I joined three local business Facebook groups and one Slack community for small agency owners. I didn't pitch anything. I just answered questions about tools and processes. After two weeks, someone asked "does anyone know how to automatically send form submissions to a spreadsheet?" I replied with a short explanation and offered to build it for them.

That turned into a $100/month client.

My current client mix:
- 1 accounting firm — $75/month (contact form → CRM + sheet)
- 1 wedding photographer — $100/month (inquiry form → Trello board + auto-reply email with pricing PDF)
- 1 landscaping company — $50/month (Google Form → scheduling sheet + SMS notification via Twilio)
- 1 small e-commerce shop — $75/month (Shopify order → inventory sheet + supplier email when stock drops below threshold)

Total: $300/month.

## Pricing That Doesn't Scare People

I price based on value to the client, not hours. A workflow that saves someone three hours a week is worth $75-100/month to them. I never charge hourly. Hourly pricing makes clients anxious and makes me feel like I'm racing a clock.

My standard packages:
- **Simple (1-2 step automations):** $50/month
- **Medium (3-5 step with conditions/branching):** $75-100/month
- **Complex (multi-app with error handling and reporting):** $150+/month

I also charge a one-time setup fee of $100-200 for the initial build. This filters out people who aren't serious and compensates me for the upfront work.

## The Part Nobody Talks About: Maintenance

Here's my honest limitation. Automations break. APIs change, tokens expire, third-party services go down, and clients modify their forms without telling me.

I spend roughly two hours per week fixing broken workflows, updating field mappings, and re-authenticating connections. That's real work, and it's why I include "maintenance and monitoring" in every monthly fee rather than charging per-fix.

I also set up error notifications on every workflow. If a run fails, I get an email immediately. This lets me fix things before the client even notices.

The other thing I do: I document every workflow in a simple Notion page per client. Each doc has the workflow diagram, which apps are connected, where credentials are stored, and step-by-step instructions for common fixes. This has saved me hours when I come back to a workflow I haven't touched in weeks.

## Mistakes I Made Early On

**Not testing with real data.** My first workflow broke because the client's form had a field called "Phone" in one submission and "Phone Number" in another. I now always test with at least five real submissions before going live.

**Overbuilding.** I once created a 14-step workflow with conditional branches, retry logic, and custom formatting. The client didn't need most of it. Now I build the simplest version that solves the problem and add complexity only when asked.

**No error handling.** Early workflows would silently fail and I wouldn't know for days. Now every workflow has an error path that emails me and logs the failure in a Google Sheet.

## What I'd Do Differently Starting Today

If I were starting from zero, I'd skip cold outreach entirely and post in community forums. I'd build two or three demo automations for common use cases (form-to-CRM, invoice-to-spreadsheet, email-to-task) and share them as templates. I'd charge $50/month for the simplest tier and raise prices after the first three clients.

I'd also set up a simple status page from day one. Clients love knowing their automations are being monitored. I use a free UptimeRobot account to ping a webhook on my n8n instance every five minutes. If n8n goes down, I get a text.

## Is It Worth It?

At $300/month for roughly four hours of work per week, that's about $19/hour. That's not life-changing money. But it's recurring revenue that doesn't require me to trade time for dollars in the traditional sense. The workflows run while I sleep. The maintenance is real but bounded.

My goal for the next six months is to reach $1,000/month by adding four more clients and raising prices on existing ones. Whether I hit that depends on consistency more than skill. The technical part is the easy part. Finding and keeping clients is the actual work.

If you're already comfortable with tools like Make or Zapier, you can start this weekend. Pick one local business

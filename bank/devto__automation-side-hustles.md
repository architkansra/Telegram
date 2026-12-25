# Automation side hustles

# How I Turned Small Automations Into a Steady Side Income

The first paid automation I ever shipped was a Google Apps Script that copied new rows from a form spreadsheet into a Slack channel and tagged the right person. It took me about forty minutes to write. The client paid $150. That ratio is what pulled me into this line of work, and it is still the core of it: small, boring automations that save someone an hour a day are worth far more to them than they cost me to build.

This is how I run that side of my business now, what I actually sell, and where it bites back.

## What People Actually Pay For

Nobody pays for "automation" as a concept. They pay to stop doing a specific repetitive task. The requests that close fastest are unglamorous:

- Moving leads from a web form into a CRM with the right tags and an owner assigned
- Syncing a spreadsheet of inventory or pricing into a storefront or quoting tool
- Pulling daily numbers from three sources into one summary email or dashboard
- Renaming, sorting, and filing incoming files by rules
- Sending follow-up messages based on status changes in a tracker

The pattern: a human is doing the same copy-paste or click sequence more than a few times per week, across two or more tools that do not talk to each other natively. If you can name the exact manual steps in one sentence, it is usually automatable.

## The Three Categories I Sell

I have stopped pitching "custom automation" and instead offer three fixed shapes. Scoping goes faster and clients understand what they are buying.

**Lead routing.** A form or inbox event triggers a chain: parse the payload, dedupe against existing contacts, create or update the record, assign an owner based on rules, notify the owner, log to a sheet. Typical price $400–$900. Built mostly in Make or n8n with a webhook entry point.

**Data sync.** Two systems need to agree on a record set. I build a scheduled job (usually Python with `requests` and `schedule`, or a Make scenario on a cron) that pulls, transforms, and upserts. Price $500–$1,200 depending on field mapping complexity and pagination.

**Scheduled reports.** Pull from APIs or sheets, aggregate, format, send. Price $250–$600. These are the easiest to template, so they have the best margin.

Anything that does not fit one of these three, I either decline or quote as a separate project with a written spec. Freeform "automate my business" requests are where scope creep lives.

## Stack and Why

- **Make** for client-facing visual flows. Clients can see and tweak it, and the UI lowers their anxiety about handoff.
- **n8n** (self-hosted on a small VPS) when a client has privacy concerns or wants no per-task pricing ceiling.
- **Python** for anything with real logic: transformations, deduplication rules, retries, pagination, file handling. I keep these as small scripts deployed on Render or Fly.io behind a webhook or cron.
- **Airtable** or **Google Sheets** as the human-facing layer when a client wants to edit rules without touching code.
- **Loom** for every walkthrough. A five-minute video prevents a thirty-minute call.

I avoid Zapier for anything high-volume. Per-task pricing can quietly turn a profitable build into a loss once volume grows, and clients feel that as a surprise bill.

## Finding Clients

Early on I sent cold emails to operations managers and founders at small service businesses. The subject line that worked best was simply "quick question about [their tool stack]" with one specific observation about a manual step I noticed from their public site or job postings. Reply rate was low, but the replies were warm.

Now most work comes from two channels:

1. **Upwork, filtered hard.** I only apply to postings that describe a manual process in concrete terms ("I export CSV from X and upload to Y every Monday"). I skip anything that says "automation expert needed" with no specifics. I also skip anything under $200; the sales cycle

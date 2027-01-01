# Automation side hustles

# How I Run a Solo Automation Side Hustle

I sell small automations to small businesses. Not AI agents or complex enterprise workflows—just the boring stuff that eats up someone’s Tuesday morning: copying leads from a form into a spreadsheet, moving orders from a store to an accounting tool, posting the same blog link across three social accounts.

I started after I got tired of manual data entry at my day job. I built one automation for my own team, showed it to a friend who runs a landscaping business, and charged him $350 to replicate it. That was my first client. I now have a steady side income from automations that run while I sleep.

Here is how I do it.

## The stack I actually use

I keep my toolbox small. Learning a new platform for every client is a quick way to burn evenings.

- **Make.com** for the core logic. It handles multi-step workflows better than Zapier for my use cases, and the free tier is enough to build and test most prototypes.
- **Airtable** as a lightweight database when a client needs something more structured than Google Sheets.
- **Google Sheets** for simple lists, lead tracking, and client dashboards.
- **Python with BeautifulSoup** for scraping public directories when no API exists.
- **Puppeteer** for sites that block basic scrapers or require JavaScript rendering.

I do not build custom software. I connect existing tools.

## A typical project, step by step

1. **Find the pain point.** I ask prospective clients to show me the task they hate most. If it happens more than once a week and involves moving data between two apps, it is a candidate.
2. **Record the process.** I have them record a five-minute Loom video doing the task manually. I watch it at 1.5x speed and write down every click, copy-paste, and decision point.
3. **Map the workflow in Make.** I build the scenario with dummy data first. A typical flow looks like: new Typeform submission → add row to Airtable → send Slack notification → create Google Calendar event.
4. **Test with real data.** I run it five times with actual customer data before showing it to the client. If an API returns an error, I fix it now, not during the demo.
5. **Hand over with a walkthrough.** I record a 15-minute Loom explaining how to turn it on, where to find logs, and who to email if something breaks. I charge extra for ongoing maintenance.

## Pricing and numbers

I price by the project, not by the hour. Hourly rates punish you for getting faster.

- Simple two-app sync: $300–$500
- Multi-step workflow with conditions and error handling: $600–$1,200
- Web scraping plus delivery to a database: $800–$1,500
- Monthly maintenance retainer: $100–$250 per automation, depending on complexity

My average build takes six to ten hours spread across a week. I cap active builds at three clients because debugging eats evenings, and I do not want this side hustle to feel like a second full-time job.

## How I find work

Most of my clients come from three places:

- Referrals from previous clients. One happy landscaping company led to two property management firms.
- Local Facebook groups for small business owners. I search for phrases like “copy paste” and “manual entry” and offer a free 15-minute audit.
- A simple one-page site that lists the specific automations I build, not a generic “digital transformation” pitch.

I do not cold email. I do not run ads. I wait for people who are already frustrated enough to search for help.

## The honest limitation

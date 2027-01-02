# Zero-cost automation

# How I Built a Zero-Cost Automation Stack That Saves Me About 6 Hours a Week

I spent two years paying for Zapier before realizing I was using about 40% of what I paid for. So I rebuilt everything on free tiers and self-hosted tools. The result runs my lead capture, client onboarding, and weekly reporting without a monthly bill. Here's the exact stack and how each piece fits.

## The Rule I Use Before Adding Any Tool

Every automation has to clear one test: does it remove a task I do more than twice a week? If not, it stays manual. Automation has a maintenance cost. A script that runs once a month will break silently and you won't notice for three weeks. I keep a small manual checklist for rare tasks and automate the boring, repetitive ones.

## The Stack

**Make.com free tier** — 1,000 operations per month. I use this for anything that touches third-party APIs (form submissions, Slack messages, email triggers). 1,000 ops sounds small but each scenario can chain several steps. I run about 12 scenarios and stay under the limit.

**n8n self-hosted** — Free. I run it on a $4/month VPS that I already had for other projects, so the marginal cost is zero. n8n handles anything with custom logic, loops, or data transformation that would burn Make ops. My onboarding flow that creates folders, documents, and calendar invites lives here.

**Google Sheets + Apps Script** — Free. This is the glue. Every automation writes to a Sheet. Apps Script triggers run on a timer (every 15 minutes, hourly, daily) and handle things like "send reminder if invoice is 3 days overdue." No external service needed.

**GitHub Actions** — Free tier gives 2,000 minutes per month on private repos. I use this for a single weekly job: pull data from three sources, generate a report, email it to myself. Runs Sunday at 6am.

**Cloudflare Workers** — Free tier: 100,000 requests per day. I use one Worker as a webhook receiver that validates payloads and writes to Sheets. It replaced a $15/month webhook service.

## The Worked Example: Lead Capture to First Reply

This is the automation that took the most iterations to get right. Here's the flow:

1. A form submission on my site hits the Cloudflare Worker.
2. The Worker validates the email, checks it against an existing list in a Google Sheet, and writes a new row if it's new.
3. A Make scenario triggers on the new row: sends me a Slack message with the lead details, and creates a draft reply in my email (not sent — I review before sending).
4. If 24 hours pass with no reply from me, an Apps Script timer sends a nudge email to myself.

The whole chain runs in about 4 seconds. Before this, I was copying form submissions into a Sheet manually and often replied 2 days late. Now the draft is waiting in my inbox within seconds of the submission.

## The Numbers

- Lead response time: from ~2 days to under 5 minutes for the draft
- Weekly reporting: from 45 minutes of manual copy-paste to zero (automated)
- Monthly cost: $0 (the VPS cost is shared with other projects)
- Maintenance time: about 30 minutes per week checking logs and fixing small breaks

## The Honest Limitation

Free tiers have ceilings, and they shift. Make.com's free tier has changed its operation counting twice in the last couple of years. I've had scenarios silently stop because I hit a limit mid-month. The fix is monitoring: I added a simple counter in my main Sheet that tracks Make ops used, and I get a Slack alert at 800. Also, debugging across four different tools means when something breaks, I spend 20 minutes figuring out which layer failed. For a single-person operation this is fine. If I had a team relying on this, I'd probably pay for one consolidated tool just for the support and unified logs.

## Where to Start

Don't build all of this at once. Pick the one task you do most often, build it in the simplest tool that can handle it, and live with it for two weeks. I started with just the form-to-Sheet flow in Apps Script. Everything else grew from there, one piece at a time. The stack looks impressive as a list, but it was built incrementally over about four months.

The constraint of zero cost actually helped. It forced me to simplify each flow until it fit within free limits, and the simpler versions turned out more reliable than the complex ones I was paying for.

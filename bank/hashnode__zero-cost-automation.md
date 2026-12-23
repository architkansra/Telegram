# Zero-cost automation

# How I Automated My Daily Workflow for $0

I used to spend about ninety minutes every morning on tasks that felt productive but weren't: copying leads from a form into a spreadsheet, sending follow-up emails, posting the same update to three platforms, and logging hours in a tracker. None of it required thinking. It just required time. So I automated it. The total monthly cost is still zero, and the time savings stuck.

Here's exactly what I built, what broke, and what I'd do differently.

## The stack

Everything runs on free tiers. That's a real constraint, not a marketing angle. Free tiers have limits, and I hit them twice.

- **Trigger layer:** Google Forms + Google Sheets. Forms feed sheets natively. No Zapier needed for this part.
- **Orchestration:** n8n (self-hosted on a free Render instance) and Make.com (free tier, 1,000 ops/month). I use both because Make's free tier runs out mid-month and n8n picks up the slack.
- **Email:** Gmail API via n8n. No SendGrid, no Mailgun. Gmail's daily send limit is 500 messages, which I never approach.
- **Social:** Buffer free tier (3 channels, 10 queued posts). I queue a week's worth of posts in one sitting.
- **Logging:** Notion free plan. A single database tracks every automated action with a timestamp and status.

## What I actually automated

**1. Lead intake (saves ~25 min/day)**

A Google Form collects name, email, and project type. On submission, n8n reads the new row, checks if the email already exists in the Notion leads database, and either updates the record or creates one. Then it sends a templated acknowledgment email through Gmail. Duplicate detection is a simple filter node comparing email strings. Not elegant, but it works.

**2. Follow-up sequence (saves ~20 min/day)**

If a lead doesn't reply within 48 hours, a scheduled n8n workflow checks the Notion database for leads with status "contacted" and last-updated older than two days. It sends a follow-up email and updates the status to "followed up." One follow-up only. I tested two and got replies that said "stop emailing me." One is the right number.

**3. Cross-posting (saves ~15 min/day)**

When I publish a post on my primary platform, Make.com watches an RSS feed. It reformats the title and link into platform-specific text templates and pushes to Buffer. Buffer queues them. I review the queue before anything goes live. I never auto-publish to all channels without a glance. I learned that the hard way when a template pulled the wrong URL and I didn't catch it for two days.

**4. Time tracking (saves ~10 min/day)**

A simple n8n workflow logs a row in a Google Sheet every time I start a timer in Toggl (via webhook). At end of day it emails me a summary of hours by project. The summary is plain text, no charts. Charts would require a paid tool or a Python script I don't want to maintain.

## What broke and how I fixed it

**Render's free tier sleeps.** n8n on Render spins down after 15 minutes of inactivity. Webhooks wake it, but cold starts take 30-60 seconds. My first fix was a cron job pinging the instance every 14 minutes. That violated Render's terms for free tiers and got flagged. My second fix was moving time-sensitive triggers to Make.com and keeping n8n for batch jobs that run once daily. This is the honest trade-off: free hosting has uptime constraints, and you work around them by splitting responsibilities.

**Make.com ran out of ops.** 1,000 operations sounds like a lot until an RSS watch fires for every post in a feed and each social channel counts as a separate operation. I now filter the RSS trigger to only posts published in the last 24 hours, which cut operations by 80%.

**Gmail throttling.** Sending 20+ emails in rapid succession from a single Gmail account triggers a temporary block. I added a 2-second delay between sends in n8n using a wait node. Problem solved. It's ugly but reliable.

## The limitation I accept

Free tiers mean zero support. When Make.com changed their free tier operation counting in a way that broke my RSS workflow, I spent three hours debugging before finding the changelog. There was no email notification. If my automation breaks at 2 AM, nobody pages me. I check a Notion status board every morning as a manual safety net. That five-minute check is the cost of free.

## Numbers after three months

- Time saved: roughly 70 minutes per day, which is about 290 hours per year.
- Monthly cost: $0.
- Maintenance time: about 2 hours per month for fixing broken nodes and updating templates.
- Net gain: still heavily positive, but only because I batch maintenance into one session instead of fixing things reactively.

## If I were starting over

I'd start with Make.com only. n8n's power is real but the self-hosting overhead (keeping Render alive, managing updates, debugging Docker containers) eats time that Make's visual interface doesn't. I'd add n8n later only when a workflow needed logic that Make's free tier can't handle, like the duplicate-check filter for leads.

I'd also build the Notion status board on day one instead of week three. Knowing what ran and what failed is worth more than any individual automation.

The whole system took a weekend to build and about two weeks of tweaking to feel stable. After that, it ran quietly in the background. That's the real payoff: not the tools, but the absence of the task.

# Zero-cost automation

# How I Automated My Entire Client Intake for $0 a Month

I used to lose two hours every Monday morning copying form submissions into a spreadsheet, drafting welcome emails by hand, and pinging myself in Slack so I wouldn't forget to follow up. I'm a solo freelancer; that time was billable time I was giving away for free. So I rebuilt the whole intake flow with tools that cost nothing, and I haven't touched it by hand since.

This is the exact stack and the exact build. Nothing here requires a credit card.

## What the automation actually does

When someone fills out my contact form, four things happen without me:

1. Their details land in a Google Sheet row with a timestamp and a lead score.
2. They get a personalized welcome email with a link to book a call.
3. A task is created in Notion with a due date three days out.
4. I get a Slack DM summarizing the lead so I can decide whether to reply personally.

Total time saved: about 90 minutes a week. Total monthly cost: $0.

## The $0 stack

- **Tally** for the form. Free tier is genuinely unlimited responses, and it exports clean JSON.
- **Make.com** for the glue. The free plan gives 1,000 operations per month. My intake flow uses 4 operations per submission, so I can handle ~250 leads a month before hitting the cap. I've never come close.
- **Google Sheets** for the database. Free.
- **Gmail** for the welcome email, sent through Make's Gmail module using my existing account.
- **Notion** for tasks. Free personal plan.
- **Slack** for the ping. Free workspace.

No Zapier (its free tier is too tight for multi-step flows), no paid CRM, no webhook host.

## The build, step by step

**Step 1: The form.** In Tally I created a form with four fields: name, email, project type (dropdown: website, app, automation), and a short "what's the problem" text field. I added a hidden field for the page URL so I know which landing page converted. Tally gives me a webhook URL for free.

**Step 2: The trigger in Make.** New scenario, trigger module "Tally — Watch Responses." I pasted the webhook URL Tally gave me. Make now fires every time a form is submitted.

**Step 3: The lead score.** This is the part most people skip, and it's what makes the rest useful. I added a "Set variable" module that scores the lead 1–5 based on project type: websites = 3, apps = 5, automation = 4. High scores (4–5) get flagged in the Slack message so I reply within an hour; low scores get a slower, templated follow-up. Scoring takes one module and saves me from triaging manually.

**Step 4: Write to Sheets.** Google Sheets module, "Add a Row." I map name, email, project type, score, source URL, and a `NOW()` timestamp into columns. I keep one sheet per quarter so it doesn't get sluggish past 10,000 rows.

**Step 5: The welcome email.** Gmail module, "Send an Email." Subject line is `Hi {{name}} — here's how we'd start`, body pulls in their project type and links to my Cal.com booking page (Cal.com's free tier handles scheduling). I write the email once and Make fills in the name. Open rate is around 68% on this email; the personalization is doing the work.

**Step 6: Notion task.** Notion module, "Create a Page" in my Leads database. Title is `Follow up: {{name}} — {{project_type}}`. Due date is set to 3 days from now using Make's date function `{{addDays(now; 3)}}`. Status defaults to "New."

**Step 7: Slack ping.** Slack module, "Send a Message" to my DM channel. Format: `New lead: {{name}} (score {{score}}/5) — {{project_type}}. Sheet row added.` The score in the message means I glance at my phone and know instantly whether to drop everything.

## The honest trade-off

Here's what I give up: Make's free tier has no priority execution and no detailed run history beyond a few days. When something breaks — and it will, usually because Tally changed a field name or Google revoked a token — I find out from a missing Slack ping, not an alert. I've lost maybe three leads in a year to silent failures. For a solo freelancer that's an acceptable loss, and the cost of upgrading to a paid plan ($9/month) would wipe out most of the savings. But if you're running a business where a missed lead costs real money, build in a fallback: a daily digest email that lists every sheet row from the last 24 hours. I added that as a separate free scenario that runs on a schedule, and it's caught every failure since.

## When to actually pay

I'd pay the moment lead volume crossed ~200/month (Make's free cap starts biting), or the moment I needed branching logic per client tier. Until then, free tiers cover it. The real cost of this system wasn't money; it was the four evenings I spent debugging a date-formatting bug in the Notion module. Budget a weekend, not an afternoon.

## Closing

Zero-cost automation isn't about being cheap. It's about removing friction from the boring parts so the expensive parts — your attention, your judgment — go where they matter. Start with the one task you do most often and most resent. Automate that first. Everything else is just more rows in a scenario.

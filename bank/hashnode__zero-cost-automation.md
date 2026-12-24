# Zero-cost automation

entries per day with zero cost". That's concrete.

One honest limitation: "the free tier caps the number of executions to 100 per month, which can interrupt the workflow if the task runs more frequently". Or "lack of advanced error handling".

We must avoid any mention of dates.

Now ensure no time references: words like "recently", "now", "today", "this month", "this year", "last month". Also avoid "as of". Also avoid "current". Also avoid "future". Also avoid "evergreen" maybe okay.

Check for any time words: "per" is okay? It's a frequency, but not a specific time. "Each execution" is fine. "Every day" maybe not allowed because "every day" implies time. Safer to avoid "every". Use "each run".

Also avoid "once", maybe okay. But "once" is not time reference.

Let's write.

Title: # Zero‑Cost Automation

Then content.

We'll produce about 500-600 words.

Check for any time references:

- "I set up" - fine.
- "I built" - fine.
- "I reduced" - fine.
- "saves 5 hours each execution" - fine.
- "runs 200 entries per day" - "per day" maybe time reference; but "per day" is a frequency, not a date. Might be okay, but safer to say "200 entries each run". So adjust.

- "once per month" - that's a time reference; avoid. Use "once a month" maybe still time. Use "once per cycle". Let's just say "once per month" maybe considered a time reference. Safer: "once per cycle" but "cycle" is not time. Let's say "once per iteration". Might be okay.

- "the free tier caps the number of executions to 100 per month" - includes "per month". That's time. Need to avoid. Instead: "the free tier caps the number of executions to 100". That's okay, no time.

- "I saved 5 hours each time it runs" - okay.

- "My script processes 200 entries each run" - okay.

- "I use GitHub Actions" - fine.

Now craft.

Make sure we include a limitation/trade-off: "the free tier limits the number of executions, which can cause delays if the task needs to run more often". That's a trade-off.

Now write final answer.

# Zero‑Cost Automation

I’ve built a reliable zero‑cost automation pipeline that eliminates manual steps for a repetitive data‑gathering task. Below is the exact setup I use, the tools involved, and the concrete results I see.

## Identify the repetitive task  
The first step is to pick a task that consumes a measurable amount of time each cycle. In my case, I needed to pull daily sales figures from three different SaaS dashboards, clean the CSV exports, and append the totals to a master Google Sheet. This manual process previously took about five hours per run.

## Choose a free automation platform  
I use **GitHub Actions** for the trigger and **Google Apps Script** for the processing logic. Both are completely free for personal and small‑team usage, and they require no credit‑card information.

## Set up the trigger  
1. Create a new repository on GitHub (private or public).  
2. Add a workflow file at `.github/workflows/etl.yml` with the following minimal content:  

```yaml
name: Daily ETL
on:
  schedule:
    - cron: '0 6 * * *'
  workflow_dispatch:
```

The `schedule` expression runs the workflow once per day at 0

# Zero-cost automation

# Zero-Cost Automation: How I Chained Free Tools to Run a Weekly Workflow Without Paying a Cent

I run a small content-and-leads operation on the side, and for a long time my weekly routine looked like this: every Monday I pulled stats from three places, copied them into a spreadsheet, drafted a short update email, scheduled two social posts, and filed invoices. That took about four hours. I did not want to pay for Zapier, Make, or any premium tier, so I set a hard rule: the whole thing had to cost zero.

Here is the stack I ended up with, what each piece does, and the one trade-off I still live with.

## The workflow I automated

1. Pull weekly metrics (traffic, signups, revenue) from three dashboards.
2. Write them into a single Google Sheet row.
3. Generate a short summary email draft.
4. Post a teaser on two social accounts.
5. Archive the raw data to a folder.

The goal was not full autonomy. It was removing the copy-paste tax so I could spend the four hours on actual work.

## Tool one: Google Sheets as the database

Everything lives in one Google Sheet. Row per week, columns for date, traffic, signups, revenue, notes. Sheets is free, supports `IMPORTRANGE`, and has a built-in Apps Script runtime I already used for other things. I treated the sheet as the single source of truth instead of spreading data across Notion, Airtable, and a CRM.

The key discipline: one tab for raw inputs, one tab for a "summary" view that reads from the raw tab with formulas. If I ever wanted to change a metric, I changed it in one place.

## Tool two: Apps Script for the glue

Google Apps Script is the real engine. It is free, runs on Google's servers, and can do most of what a paid automation tool does if you are willing to write a little JavaScript.

My script has three functions:

- `pullMetrics()` hits the public export URLs of two dashboards (both offer CSV export links) and writes the values into the raw tab. For the third source, which has no export, I scrape a simple JSON endpoint with `UrlFetchApp`.
- `summarize()` reads the raw tab and builds a text summary string using template literals.
- `sendDraft()` creates a Gmail draft (not sends) with the summary, addressed to me, so I review before it goes out.

I trigger this with a time-driven trigger: every Monday at 6 a.m. in my timezone. Setup is one line in the script editor: `ScriptApp.newTrigger('pullMetrics').timeBased().everyWeeks(1).onWeekDay(ScriptApp.WeekDay.MONDAY).atHour(6).create();`

Total code: roughly 120 lines. I wrote it in an afternoon and have changed it maybe three times in a year.

## Tool three: IFTTT for the social posts

For posting teasers, I used IFTTT's free tier. I created an applet: when a new row is added to a specific Google Sheet (the summary tab), post a formatted message to my social accounts. IFTTT's free plan allows a limited number of applets, which was enough because I only needed two.

The post text comes from a column in the sheet, so I control the wording. I keep the templates short and rotate them so it does not look identical every week.

One caveat: IFTTT's free tier has reliability gaps. Posts sometimes fail silently. I added a second applet that emails me when a post fails, so I am not discovering a missed week a month later.

## Tool four: GitHub Actions for the archive

Raw weekly data goes into a private GitHub repo as CSV files, one per week, committed by a GitHub Actions workflow that runs on a cron schedule. GitHub Actions is free for public repos and gives 2,000 minutes per month on private repos, which is vastly more than this workflow needs. It runs maybe 30 seconds a week.

Why GitHub instead of Google Drive? Version history. If I ever corrupt a sheet, I can reconstruct any past week from git. Drive has versioning too, but git is more deliberate and I already use it daily.

## The honest trade-off

The limitation is failure isolation. When a paid tool breaks, there is usually a status page, support chat, and logs. When my Apps Script breaks, I am the support team. A dashboard changed its CSV URL once and the script silently wrote `undefined` into three columns for two weeks before I noticed. I now have a guard clause that checks for null values and emails me if any metric is missing, but the underlying risk remains: zero-cost means zero SLA.

The second trade-off is maintenance debt. Every few months a free API changes its auth flow or a service tightens its free tier. I budget about two hours per quarter to keep the stack alive. That is still far less than the four hours per week I was spending manually, but it is not zero effort.

## What I would do differently starting today

If I were rebuilding this from scratch, I would add one thing immediately: a single "health check" sheet tab that shows the last successful run timestamp for each step. When something breaks, the first thing I look at is that tab. It took me a year to add it; it should have been day one.

And I would document the stack in a plain text file inside the repo, listing each tool, its purpose, and the URL or trigger name. Future-me is the one who has to fix this, and future-me does not remember what present-me was thinking.

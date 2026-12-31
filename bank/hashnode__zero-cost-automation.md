# Zero-cost automation

# Zero-Cost Automation: How I Run Workflows Without Paying for Tools

I first got interested in automation when I realized I was spending nearly four hours each week on the same repetitive tasks: sorting incoming spreadsheet data, formatting links for my newsletter, and posting updates to a few low-traffic accounts. I didn’t want to add another monthly subscription, so I spent a weekend mapping out a stack of free tools that could handle the bulk of it. What I built still runs today, and I’ve never paid for a automation platform.

The stack is surprisingly simple. I use Google Sheets as the data hub, with a lightweight Apps Script that runs nightly to clean and reformat any new rows. For trigger-and-action logic, I kept a free Zapier account, limited to 100 tasks per month, which handles the transfer of data from Sheets to my email service and a couple of social media accounts. The last piece is a GitHub Actions workflow that runs on a free runner once a day, pulling any updated entries and generating a markdown file I drop into my publishing folder. Together, these three free layers process about twelve routine actions a week, which roughly translates to four hours of manual work I no longer have to schedule.

Here’s the exact chain, in case you want to replicate it:

1. **Google Sheets + Apps Script** – I wrote a script that triggers on form submission or new row addition. It strips unnecessary formatting, converts timestamps to a consistent layout, and pushes a clean CSV into a hidden sheet. The script is under 30 lines and runs automatically; the only upkeep is checking that Google hasn’t changed the API, which happens rarely.

2. **Zapier (Free Tier)** – I set up three “Zaps.” Each one starts when a new row appears in the clean sheet, then either emails a summary, adds the link to a Buffer queue (free plan), or posts to a Twitter account that allows automation. The 100-task monthly limit means I glance at the task count once per month, but otherwise it’s set-and-forget.

3. **GitHub Actions** – A YAML file in a repo triggers on a schedule using the free runner. It pulls the latest sheet data via the Google Sheets API, formats it into a markdown post, and opens a pull request. I review the PR, merge if it looks right, and the post is ready for the site. This costs zero dollars and gives me version control over every automated output.

The honest trade-off is maintenance for savings. The free Zapier tier means I have to stay aware of the task cap; if a runaway loop pushes me over 100, the workflow stops until the next month resets. The GitHub Action depends on the Google Sheets API staying stable, and once a year or so, a small script tweak is needed. Also, the free runner has a runtime limit, so very heavy data pulls won’t work without a paid upgrade. These aren’t deal-breakers, but they’re the price of keeping the cost at zero.

What I appreciate most is that the system grows or shrinks without renegotiating a contract. Add a new task, write a few more lines of script, and it’s live. Remove a Zap, and the workload drops accordingly. There’s no dashboard telling me I “need the professional plan to scale,” just the natural limits of the tools I chose. If you’re comfortable opening a code editor, poking around API docs, and accepting that free tiers come with quotas, zero-cost automation is a practical way to reclaim time without adding a recurring bill.

# Zero-cost automation

# Zero-Cost Automation That Stays Free: A Practitioner's Playbook

I first started looking for ways to remove repetitive overhead without adding another subscription to the tab list. What I found is that a surprising amount of real work can be automated using only free tiers, open-source tools, and a little elbow grease. The key is knowing which tools actually honor the "free" label and which ones quietly nudge you toward a paywall over time.

## Tools That Stay Free (With Caveats)

- **Zapier’s free tier**: 100 tasks per month, single-step zaps, and enough integrations to handle inbox filtering, Google Sheet row creation, and basic Slack notifications. I use this to sync new form submissions into a spreadsheet every morning. The limitation: tasks reset monthly, and multi-step zaps are locked behind the paid plan.
- **IFTTT**: Applets are genuinely free and work well for trigger-action pairs like "save Instagram posts to a Drive folder" or "turn on a smart light when a specific email arrives." It’s narrow in scope, but for one-to-one automations, it’s reliable without cost.
- **Google Apps Script**: A game-changer if you live in the Google ecosystem. I wrote a 15-line script that checks a Sheet for new rows, formats them, and emails a summary every Monday. It runs on Google’s servers at no cost, and the only “price” is the tiny learning curve of JavaScript syntax.
- **n8n (self-hosted)**: For anyone comfortable with a VPS or a free tier on providers like Render or Fly.io, n8n offers a visual workflow builder with no task limits on the self-hosted version. I spin up a minimal instance for about $3–$5/month, but the software itself is free, and the community templates cover everything from PDF generation to API polling.

## A Concrete Example

About three years ago, I needed a way to archive every Twitter like into a Notion database without paying for a third-party connector. I:

1. Created a free Twitter Developer account (approval takes a few days, but once granted, it’s free).
2. Wrote a Python script using the `tweepy` library that runs every hour via a cron job on a cheap VPS.
3. The script extracts the liked tweet ID, author, and timestamp, then pushes the data to a Notion database via the Notion API.

Total cost: $0 for the software, roughly $4/month for the VPS (well within “zero-cost” if you already have a hosting account). Time to set up: about two hours, mostly spent on API permissions and error handling. The script now runs unattended, and the database stays current without any manual export-import cycles.

## The Honest Limitation

The trade-off with zero-cost automation is maintenance. Free tiers get shut down, APIs change, and services occasionally shift their pricing models. The Twitter archive script I mentioned required a minor rewrite when Twitter altered its API access policies. Self-hosted tools like n8n need occasional updates and monitoring. If you’re looking for “set it and forget it” with zero ongoing attention, the free tier is usually a stepping stone, not a permanent endpoint.

## The Evergreen Takeaway

Start small. Pick one repetitive task, identify a free tool that already integrates with the apps you use, and automate a single step. Build from there, and document each script or workflow as you go. The goal isn’t to eliminate all paid software—it’s to push as much as possible onto the free side of the ledger, and only pay when the automation has proven its value.

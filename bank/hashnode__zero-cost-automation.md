# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use (And Where It Breaks)

I run a small content operation from a laptop and a phone. For two years I paid between $40 and $90 a month across Zapier, Buffer, and a scheduling tool that shall remain nameless. The output did not justify the bill. I cancelled everything, rebuilt the same workflow on free tiers, and have been running it for roughly eighteen months without spending a dollar on software.

This is the exact stack, the numbers, and the one place where it genuinely hurts.

## The Rule I Set For Myself

Every step had to be replaceable by a tool with a permanent free tier or an open-source self-hosted option. "Free trial" did not count. If a tool's pricing page said "free forever" only for individual users, that was fine, because I am an individual user.

The second rule: no step could require me to babysit it more than once a month. Automation that needs weekly manual intervention is just a slow to-do list.

## The Workflow

The pipeline I care about: collect ideas from three sources, turn each into a draft, schedule the draft, then archive the original idea so I never process it twice.

**Step 1 — Collection.** I keep a Google Sheet as the single inbox. Three inputs feed it:

- An IFTTT applet (free tier, up to 2 applets) that pushes starred RSS items into a new row.
- A Google Apps Script trigger that runs every 6 hours and pulls flagged emails from a Gmail label into the same sheet. The script is about 40 lines of JavaScript. It uses `GmailApp.search('label:ideas is:unread')`, writes sender, subject, and snippet to the sheet, then marks each email read.
- A manual "Add to Sheet" shortcut on my phone for things I see on the go.

**Step 2 — Drafting.** A GitHub Actions workflow runs daily at 06:00 UTC (free tier gives 2,000 minutes per month; this job takes about 90 seconds). It checks out the repo, reads the sheet via the Google Sheets API, and for each row where the status column is empty it calls a local template engine I wrote in Python. The template fills a markdown file from a prompt I keep in a config file, commits it to a `drafts/` folder, and updates the row status to `drafted`.

**Step 3 — Scheduling.** I use Buffer's free tier for two accounts, three posts per account per day. A second GitHub Actions job runs at 07:30 UTC, reads new files in `drafts/`, and posts them to Buffer through their API. I added a small guard: it only pushes files whose filename contains today's date, so I control cadence by renaming files.

**Step 4 — Archiving.** Once a draft has been pushed, the sheet row moves to an `archive` tab via a `moveTo` call in Apps Script. I never delete anything. Storage is free and the audit trail has saved me twice when a draft disappeared.

## The Honest Numbers

- Monthly software cost: $0.
- Time spent maintaining: about 2 hours per month, mostly when an API changes a parameter name.
- Failure rate: roughly one silent failure every 6 to 8 weeks. Always an auth token expiring. I catch it by checking the archive tab; if it has not grown in 48 hours, something is wrong.
- Throughput: about 15 to 20 drafts a week, of which I publish maybe 6. The rest become a backlog I prune quarterly.

## Where It Actually Breaks

Here is the trade-off I promised. Free tiers are priced for individuals, but they are also priced for *occasional* use. The moment my volume crossed about 25 drafts a week, two things happened at once.

First, GitHub Actions queued jobs behind other users and my 06:00 run sometimes started at 06:22. That is fine for drafts, but it would not be fine for time-sensitive publishing.

Second, Buffer's free tier caps at 10 scheduled posts per account. I hit it on a Tuesday and my Wednesday content had to wait until midnight to be queued. I now keep a manual "overflow" folder and push it by hand on slow days.

The deeper issue: I have no support channel. When the Sheets API quietly changed a response field last year, I lost four days of drafts before I noticed. A paid tool would have emailed me. A free tool shrugs.

## What I Would Not Automate

I do not automate the final publish decision. Every draft sits in the `drafts/` folder until I open it, edit it, and move it to `publish/` by hand. That single manual gate is the only reason the system has not posted something embarrassing. Automation is good at moving bytes. It is bad at taste.

## If You Want To Copy This

Start

# Zero-cost automation

# How I Automated 80% of My Routine Work for $0

I used to spend roughly twelve hours a week on tasks that required no real thinking: copying rows between spreadsheets, pinging people on Slack, renaming files, posting screenshots, checking whether a deploy succeeded. None of it was hard. All of it was draining. And none of it needed to be done by a human.

Over the course of a month, I automated most of it without spending a cent. This is the exact stack, the actual steps, and the one trade-off nobody warns you about.

## The rule I started with

Before touching any tool, I wrote down every recurring task I did more than twice a week. Then I sorted them into two buckets: "decisions required" and "no decisions required." Only the second bucket got automated. The first bucket stayed manual, because automating judgment calls is where people waste weeks building brittle systems.

The no-decision bucket turned out to be about 80% of my routine work. Renaming screenshots to a consistent format. Appending form submissions to a tracking sheet. Sending a status message when a build finished. Moving files between folders. Generating weekly summary emails from a template. None of these needed a brain.

## The $0 stack

Here is what I actually use, and what each piece does.

**Zapier free tier** — 100 tasks per month, single-step Zaps only. I use it for the simplest glue work: when a row lands in a Google Form, append it to a master sheet; when a Stripe payment succeeds, append a row to a revenue log. Single-step means no branching, no filters, no loops. That limitation actually kept me disciplined. If I needed branching, I moved the task to a script.

**Make (formerly Integromat) free tier** — 1,000 operations per month. I use this for anything with two or three steps, like "when a new file appears in a Dropbox folder, rename it using a pattern, then Slack me the link." Make's visual builder is faster than writing code for mid-complexity flows, and 1,000 operations covers a surprising amount if you keep scenarios tight.

**GitHub Actions free tier** — 2,000 minutes per month on private repos, unlimited on public ones. This is where I do anything that needs code: parsing CSVs, generating reports, hitting APIs. A cron-scheduled workflow that runs every Monday at 6 AM, pulls data from three sources, writes a summary, and commits it to a repo. Zero cost, version controlled, and I can read the logs when something breaks.

**Google Apps Script** — completely free, runs inside the Google workspace. I have a script that watches a specific Gmail label and forwards matching emails to a Slack webhook. Another one generates a PDF from a Google Doc template and emails it. No server, no deploy, no billing account.

**Windows Task Scheduler / cron on a Mac** — for local-only tasks. A Python script that runs every night at 2 AM, renames the day's screenshots using a date-plus-context naming convention, and moves them into project folders. This one needed no cloud service at all.

**Slack incoming webhooks** — free, unlimited posts to a channel. Every automation above ends by pinging a channel called #automated-log. If something runs and I never hear about it, I assume it broke.

## The actual numbers

After a month, my recurring task time dropped from roughly twelve hours a week to about two and a half. Most of that remaining two and a half is reviewing the automated output, because I do not fully trust any system I built in a weekend.

The Zapier free tier handled about 40 tasks a month. Make handled about 600 operations. GitHub Actions used roughly 45 minutes of the 2,000 available. Apps Script ran daily with no quota issues. Total spend: zero dollars.

## How I avoided building brittle automations

The biggest mistake I made early was building automations that assumed clean data. A form submission with a missing email field would crash a Zap, and I would not notice for a week. Three changes fixed this.

First, I added a notification at the end of every flow. Not a success notification — a "this ran" notification. If the #automated-log channel goes quiet for a day, I know something stopped.

Second, I kept each automation to one job. A Zap that does three things is a Zap that breaks in three places, and debugging is painful when the failure could be any of them.

Third, I built a manual fallback for everything. Every automated process has a one-page doc saying "if this stops working, here is how to do it by hand." I have needed that doc twice. Both times, the fallback took fifteen minutes, and I fixed the automation the next day instead of panicking.

## The trade-off

Here is the honest part. Zero-cost automation means you are the support team. When Zapier changes an API connector, or Make renames a module, or GitHub Actions updates its runner images, your automations break and you fix them on your own time. There is no SLA, no ticket system, no one to call. I spend roughly one hour a month maintaining these systems. That is still a massive net win against twelve hours of manual work, but it is not zero effort. It is zero dollars and non-zero attention.

The other trade-off: free tiers have limits that shape your design. I cannot build a flow that processes 5,000 rows a day on Zapier's free plan. I cannot run a long-running job on GitHub Actions without burning through minutes. So I design around constraints, and sometimes that means a manual step where an automated one would be cleaner. That is a fair trade for not paying.

## Where to start

If you want to try this, do not automate everything at once. Pick one task you do at least three times a week that involves no decisions. Write it down as a sentence: "When X happens, do Y." If you can write that sentence without using the word "decide," it is automatable. Build that one flow, let it run for two weeks, and confirm it is reliable before adding the next.

Most people fail at automation not because the tools are hard, but because they automate too much too fast and cannot tell which piece broke when something goes wrong. Start with one. Make it boring. Make it reliable. Then add the next.

The goal was never to build an impressive system. The goal was to get my evenings back. That part worked.

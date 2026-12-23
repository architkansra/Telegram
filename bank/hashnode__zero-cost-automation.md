# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Use to Remove Repetitive Work

I run a small service business on the side, and for a long time I assumed automation required either a paid tool subscription or writing a backend I couldn't maintain. Neither turned out to be true. The entire workflow that handles my inbound leads costs exactly zero dollars per month, and it has been running unchanged for a long stretch. This post is the honest version of how that works, including the part that nobody warns you about.

## What "zero-cost" actually means

It does not mean free labor. It means free *infrastructure*. Someone still designs the flow, tests the edge cases, and fixes it when a vendor changes an API. If you are billing your own time at anything above minimum wage, a badly chosen automation can cost more than it saves. The right mental model is: you are trading a small block of upfront thinking for a recurring chunk of saved attention.

My rule of thumb is simple. I only automate a task if it meets two conditions:

1. It repeats at least weekly.
2. It takes more than five minutes per occurrence, or it requires me to remember to do it.

If a task takes thirty seconds once a month, automation is theater. I leave it alone.

## The free stack

These are the tools I actually rely on. Nothing here requires a credit card to start.

- **Make (formerly Integromat)** — 1,000 operations per month on the free tier. This is the backbone. It connects apps with visual logic, branching, and error handling.
- **Google Apps Script** — free with any Google account. I use it for anything touching Gmail, Sheets, or Calendar that Make handles clumsily.
- **Telegram Bot API** — completely free. My notification layer. I have never paid for a push notification and never intend to.
- **Airtable free tier** — 1,000 records per base, 5 GB of attachments. Good enough for a lead tracker for a long time.
- **Google Sheets** — the fallback database. Ugly, reliable, and every other tool speaks it natively.
- **cron-job.org** — free scheduled HTTP requests. I use it to trigger flows that need to run at a specific time.
- **GitHub Actions** — 2,000 free minutes per month on private repos. I use it for anything that needs actual code execution on a schedule.

I deliberately avoid Zapier's free tier for anything serious. One hundred tasks per month disappears in about three days for a busy inbox. Make's 1,000 operations is the floor that makes real work possible without paying.

## The concrete example: lead triage

Here is the flow that runs my inbound pipeline. A prospect fills out a contact form on my site. From that single event, five things happen with no human input.

**Step 1: Capture.** The form posts to a webhook. Make receives the payload — name, email, company, budget range, and a free-text description of the project.

**Step 2: Log.** Make creates a record in Airtable with all fields plus a timestamp and a status of "new." If Airtable is unreachable, the fallback writes the same row to a Google Sheet via a second module. I learned to add the fallback the hard way.

**Step 3: Score.** A simple router checks the budget field. Under $500 gets tagged "small." Between $500 and $2,000 gets "standard." Above $2,000 gets "priority." This is not machine learning. It is an if-statement, and it is right often enough to be useful.

**Step 4: Respond.** The prospect receives a templated email within ninety seconds. The template pulls their name and references the project type they selected. It sets expectations: I will reply within one business day with either a quote or a polite decline.

**Step 5: Notify.** I get a Telegram message with the name, budget tier, and a one-line summary. Priority leads also trigger a second message thirty minutes later if I have not acknowledged them.

Before this existed, I was manually reading each inquiry, copying details into a spreadsheet, drafting a reply, and setting a reminder. That was roughly six minutes per inquiry at about twelve inquiries per week. The automation removed roughly seventy-two minutes of weekly work and, more importantly, removed the failure mode where I simply forgot to reply for three days

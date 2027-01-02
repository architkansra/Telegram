# Zero-cost automation

# How I Automated My Freelance Workflow for Exactly $0

I run a one-person freelance business on the side of my day job. About two years ago I noticed I was spending roughly nine hours a week on work that was not writing, designing, or talking to clients. It was invoicing, file moving, follow-up emails, expense logging, and status updates. Nine hours is an entire working day I was giving away every week.

I could not afford to hire a virtual assistant, and I was skeptical of "automation" because every tool I looked at wanted $20–$50 a month. So I set myself a constraint: automate as much of that nine hours as possible using only free tiers and open-source tools. Total budget: zero dollars.

This is what actually worked, what did not, and the one trade-off I accepted.

## The audit before the tools

Before touching any tool, I wrote down every task I repeated more than twice a week. Then I estimated minutes per occurrence and occurrences per week. That gave me a ranked list by total weekly minutes.

The top five were:

1. Sending invoice reminders — 90 minutes/week
2. Moving delivered files into client folders and archiving originals — 70 minutes/week
3. Logging expenses from receipts — 60 minutes/week
4. Sending "project received / starting work" acknowledgement emails — 45 minutes/week
5. Posting a weekly status update to a client Slack channel — 40 minutes/week

That is 305 minutes, just over five hours, from five tasks. I decided to automate those five and leave everything else manual. Five hours back per week was a worthwhile target.

## Tool 1: Email triggers and templates (free)

The single highest-leverage free tool was the email client I already used. Gmail's built-in filters plus canned responses (Templates) handled task 4 almost entirely.

I created four templates: "received and starting," "mid-project check-in," "delivery with invoice attached," and "late payment nudge." Each has placeholder fields I fill in by hand — client name, project name, invoice number. Filling three fields takes about 20 seconds versus writing from scratch at three minutes.

Filters auto-label incoming emails by client domain and project keyword, so when I open my inbox I see only what needs a reply. I did not use any third-party email automation. The native tooling was enough and it costs nothing.

Time saved: roughly 35 minutes per week on task 4.

## Tool 2: Zapier free tier for the "glue" work

Zapier's free tier allows five single-step Zaps with 100 task runs per month. That sounds tiny, but for a solo freelancer it is plenty if you are disciplined.

I built three Zaps:

- When a new row is added to my Google Sheets invoice tracker with status "sent," wait 7 days, then send me a Gmail reminder to follow up. (I do not auto-email clients reminders. I tried that and it felt aggressive. A prompt to me to send the nudge manually was the right balance.)
- When a file is uploaded to a specific Google Drive folder named "Delivered," move it to the client's archive folder and log the move in Sheets.
- When I star an email with subject "expense," append the sender name, date, and amount to an expense sheet. I still attach the receipt manually.

Each Zap is single-step, which keeps them inside the free tier. Multi-step Zaps would cost money, so I avoided them.

Time saved: about 50 minutes per week across tasks 1, 2, and 3.

## Tool 3: Google Sheets as the single source of truth

I replaced three separate tools — a Notion project board, a manual invoice log, and a budget spreadsheet — with one Google Sheet. Tabs: Clients, Invoices, Expenses, Tasks. Everything that other tools needed to reference pointed at this sheet.

The honest reason: I was maintaining the same data in three places and they disagreed. Unifying them saved no automation minutes directly, but it removed the weekly reconciliation step I had not even counted in my original audit. That was another 20 minutes I had not realized I was losing.

## Tool 4: Make.com free tier for the Slack status update

Zapier free tier was full, so I used Make.com's free tier (1,000 operations per month) for task 5. I built one scenario that runs every Friday at 17:00: it reads my Tasks sheet for rows marked "completed this week," formats them into a short message, and posts to the client's Slack channel via a webhook.

This one is the most fragile. If the client renames a channel or revokes the webhook, it breaks silently. I check it manually every Friday before it runs, which eats about five minutes. Net savings: 35 minutes per week.

## Tool 5: Open-source for the rest

For file renaming and bulk operations I use a small shell script I wrote. It takes a folder of delivered files, renames them to a consistent pattern (Client_Project_vN.ext), moves them to the right archive path, and writes a log line. I run it from the terminal.

For receipt capture I use a free open-source expense tracker that runs locally. I photograph receipts on my phone, drop them into a watched folder, and the tool OCRs them into a CSV I import into my expense sheet. OCR accuracy is around 85 percent, so I still review, but review is ten seconds per receipt versus a minute of typing.

## What I chose not to automate

I did not automate client communication beyond templates. I tried an auto-reply bot once and a client asked if I was "even reading their email." That cost me more in trust than it saved in time. Automation in client-facing moments has a ceiling, and I hit it.

I also did not automate invoicing itself. I generate invoices manually from a template. The reason is simple: wrong invoice amounts are expensive to fix, and the manual step takes four minutes. The error risk of automating it outweighs the time saved.

## The trade-off I accepted

Here is the honest limitation: everything I built is held together with free tiers that can change or disappear. Zapier has adjusted its free tier before. Make.com could follow. Google could remove a feature. My entire five-hour saving depends on the continued generosity of companies that owe me nothing.

The mitigation is that every Zap and scenario is documented in a single text file with screenshots. If a tool disappears, I can rebuild the logic in another tool in an afternoon. It is not zero effort, but it is bounded effort.

The other trade-off: I now maintain the automation. Debugging a broken Zap at 11pm before a client deadline is real work. Over a year I probably spent 15 hours total maintaining these systems. Net savings across the year: roughly 240 hours. The ratio is still 16:1 in my favor.

## The numbers

- Hours automated per week: 5.1
- Tools used: 5 (Gmail, Zap

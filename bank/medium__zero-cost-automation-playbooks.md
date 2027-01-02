# Zero-cost automation playbooks

# Zero-Cost Automation Playbooks I Actually Run

I've spent the last four years building automation playbooks that cost exactly zero dollars to run. Not "free tier for now" zero. Not "credit card required but you can cancel" zero. Genuinely zero dollars, using tools that have no expiration on their free tiers.

This isn't theory. Below are the three playbooks I run weekly, the tools I use, and the exact steps. I'll also tell you where each one breaks down, because every free automation has a crack in it.

## What "Zero-Cost" Actually Means

A zero-cost automation playbook has three hard requirements:

1. No paid tier needed for normal operation volume
2. No credit card required to start
3. No trial that expires in 14 days

If a tool requires any of the above, it's not zero-cost. It's "deferred-cost." I track this strictly because the entire point is building systems that don't die when a trial ends.

## Playbook 1: The Content Repurposing Loop

**Goal:** Take one long-form piece of writing and turn it into 6 social posts and 2 email snippets without manual reformatting.

**Tools:** Google Docs (free), Make.com free tier (1,000 operations/month), Google Sheets (free), Buffer free tier (3 channels).

**Steps:**

1. Write the long-form piece in Google Docs. Use a consistent heading structure: H1 for title, H2 for each main point, H3 for sub-points.
2. In Make.com, build a scenario triggered by a new row in Google Sheets. That row contains the Doc link and a status column set to "ready."
3. Make.com reads the Doc, extracts each H2 section as a separate text block, and writes each block to a new row in a "snippets" sheet.
4. A second scenario watches the snippets sheet. For each row, it reformats the text to 280 characters or fewer using a simple text-truncation module, then pushes it to Buffer's queue via API.
5. Buffer publishes across the connected channels on its own schedule.

**Volume:** About 8 long-form pieces per month, producing roughly 48 social posts and 16 email snippets. Well within the 1,000 operation limit.

**Where it breaks:** Make.com's free tier caps at 1,000 operations per month, and each Doc read can consume 3-5 operations depending on section count. If I write a 20-section piece, that single Doc eats 20+ operations. I've hit the cap twice. The fix is batching—only processing Docs on Mondays and Thursdays, not in real time.

## Playbook 2: The Lead Capture and Nurture Pipeline

**Goal:** Capture leads from a form, tag them by interest, and send a 5-email sequence without paying for an email marketing platform.

**Tools:** Tally.so free tier (unlimited forms), Google Sheets (free), Brevo free tier (300 emails/day), Make.com free tier.

**Steps:**

1. Build the form in Tally.so. Add a dropdown for "interest area" with 4-5 options. Tally sends webhook data on every submission—no polling needed.
2. Make.com catches the webhook, writes the lead to Google Sheets with columns: name, email, interest, date, sequence_status.
3. A second Make.com scenario runs daily at 9 AM (Make.com's scheduling is free). It queries the sheet for rows where sequence_status is empty and date is today or older.
4. For each matching row, it calls Brevo's API to send Email 1 (the welcome email), then updates sequence_status to "email_1_sent."
5. On subsequent days, the same scenario checks for rows at "email_1_sent" with date+1, sends Email 2, and updates status. This repeats for 5 emails over 5 days.

**Volume:** Roughly 15-20 new leads per week. Five emails per lead means 75-100 Brevo sends per week—far under the 300/day limit.

**Where it breaks:** Brevo's free tier allows 300 emails per day, but it does not allow removing their logo from emails. Every email has a small Brevo footer. For a professional audience, this looks slightly less polished. Also, if a lead's email bounces, Brevo's free tier doesn't give detailed bounce reporting—you just see "failed." I manually check the sheet weekly and delete bounced addresses.

## Playbook 3: The Research Digest

**Goal:** Compile a weekly digest of 10-15 articles from specific RSS feeds, summarize each in 2-3 sentences, and deliver to a Slack channel.

**Tools:** Feedly free tier (basic RSS reading, 100 sources), Google Sheets (free), Make.com free tier, OpenAI free tier (via their API with $5 free credit), Slack free tier.

**Steps:**

1. In Feedly, create a board called "Digest Sources" and add 12 RSS feeds. These are industry blogs I trust.
2. Make.com scenario triggers every Monday at 6 AM. It calls Feedly's API to pull the latest 20 articles from the board.
3. A filter module keeps only articles published in the last 7 days (comparing the article's published date to current date).
4. For each remaining article (usually 10-15), Make.com sends the title and URL to OpenAI's API with a prompt: "Summarize this article in 2-3 sentences based on the title. Do not fabricate details beyond what the title implies."
5. OpenAI returns the summary. Make.com formats it as a Slack message and posts to a dedicated channel.

**Volume:** 15 articles summarized weekly. Each summary call uses roughly 150 tokens. Monthly token usage is around 9,000 tokens—well within the $5 free credit, which at current rates lasts me about 6 months.

**Where it breaks:** The OpenAI free credit is not renewable. Once the $5 is gone, this playbook stops unless I pay. I've been tracking usage carefully, and at my current rate, I'll exhaust it in about 4 months. I'm already testing a replacement: using a smaller open-source model via Hugging Face's free inference API. The summaries are noticeably worse—more generic, less specific—but acceptable for an internal digest. The trade-off is quality versus permanence.

## The Common Failure Pattern

All three playbooks share the same vulnerability: they depend on free tiers that can change. Make.com has not changed their free tier in two years, but it could. Tally.so could add a form submission limit. Feedly could restrict API access.

I mitigate

# Zero-cost automation

# How I Built a Zero-Cost Automation Stack for a One-Person Business

I run a solo consulting practice. For the first two years, I did everything by hand: lead capture, follow-up emails, invoice reminders, and social scheduling. When I finally sat down to automate, I set one constraint: spend zero dollars per month. The stack below is what I still use.

## The Problem I Started With

My week had four recurring time sinks:

- Copying form submissions into a spreadsheet
- Sending a “got your message” email to new leads
- Creating a task in my project tracker for each new client
- Posting the same weekly update to two social channels

None of it was hard. It was just constant, and it interrupted deep work.

## The Tool Stack (All Free Tiers)

I did not buy a single subscription. These are the pieces:

- **Google Forms + Google Sheets** — free with a personal Google account. Forms feed directly into Sheets.
- **Google Apps Script** — free, runs on Google’s servers, sends email through Gmail and can manipulate Sheets rows.
- **Make** — free tier includes 1,000 operations per month. Enough for a solo operator with low volume.
- **Zapier** — free tier includes 100 tasks per month, single-step Zaps only. I use it for the one integration Make handles poorly.
- **Notion** — free personal plan. Holds my client database and content calendar.
- **IFTTT** — free plan allows 2 applets. I use both for social cross-posting.
- **Slack** — free tier. Receives notifications only; I never pay for message history.

Total monthly cost: $0.

## A Real Workflow: Lead Capture to First Reply

This is the automation that saved me the most time. It runs in under ten seconds per lead.

1. A prospect fills out a Google Form on my site.
2. The response lands in a Google Sheet automatically.
3. An Apps Script trigger fires on form submit and sends a templated reply email from my Gmail. The script also stamps the row with “Replied: Yes.”
4. Make watches the same Sheet. When a new row appears with “Replied: Yes,” it creates a page in my Notion client database with the lead’s name, email, and source.
5. Make sends a single Slack message to my #leads channel: name + source + link to the Notion page.

Five steps. Zero manual copying. The only human step is me reading the lead and deciding whether to book a call.

## What I Automate vs. What I Keep Manual

I automate anything that is deterministic and low-stakes: data entry, status stamps, reminders, cross-posting. I keep manual anything that requires judgment: pricing quotes, proposal writing, and any client-facing message beyond the first auto-reply.

This split matters. Automating judgment-heavy tasks is where solo operators burn reputation.

## The Honest Trade-off

Free tiers cap your volume, and the caps are real. Make’s 1,000 operations per month sounds generous until a scenario runs six steps per lead; at that rate, 167 leads exhausts the month. Zapier’s single-step limit means multi-step logic has to live in Make or in code. IFTTT’s two-applet ceiling means I cannot cross-post to more than two channels without paying.

The other cost is maintenance. Free tools change limits, rename features, and deprecate endpoints without warning. I spend roughly two hours per month fixing broken scenarios. That is the price of zero dollars.

## Getting Started Checklist

1. List every task you repeat weekly. Circle the ones with no judgment involved.
2. Build one automation end to end before adding a second. Verify it runs for a week.
3. Add a monthly review: check operation counts, fix what broke, delete what

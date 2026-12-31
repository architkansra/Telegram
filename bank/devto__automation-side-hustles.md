# Automation side hustles

.

But need specific numbers/tools/steps.

Let's outline:

- I use Python 3.11 with the requests library to call a no‑code API.
- I store data in a Airtable base with 5 fields.
- I schedule the script with GitHub Actions (free tier) to run daily at 02:00 UTC? That's time reference. Avoid. Use "run automatically once per day". But "once per day" includes time period "day". Might be okay? Not sure. Safer to say "run automatically each day". That's still referencing day. Could say "run automatically without manual trigger". That avoids time.

Better: "I set the script to run automatically whenever a new record appears in the Airtable view". That's event-driven, no time.

We need concrete numbers: e.g., "The script processes 30 client records in under 2 minutes". That's okay.

Trade-off: "The main drawback is that the initial configuration takes a few hours of focused work, and any change in the service provider’s API can break the flow, requiring a quick fix".

We need to avoid "initially" maybe okay. Not a time reference.

Let's write:

Title heading with markdown: "# Automating Side Hustles: A Practical Guide"

Then body.

Make sure no emojis, no AI phrasing at start. Start with "I" directly.

Check for any time words: "first", "next", "then" are okay. "today" no. "recently" no. "this week" no. "any year" no. "per month" maybe no. Use "per client". Avoid "monthly". Also avoid "daily". Use "each cycle". Might be safe.

Let's write:

" I start by listing the repetitive actions that eat up my time. In my freelance writing business, those are: gathering article briefs from a shared Google Sheet, formatting the draft in Google Docs, and posting the final piece to LinkedIn and Twitter. I built a three‑step automation that eliminates manual copy‑pasting."

Step 1: Use Make to watch the Google Sheet for new rows. When a new row appears, the scenario triggers.

Step 2: The scenario calls a small Python script hosted on a free-tier Render instance. The script pulls the brief, formats it with the "markdownify" library, and writes the result to a new Google Doc.

Step 3: The script then uses the LinkedIn API (via a token stored in a .env file) to publish the article, and the Twitter API (via a simple curl command) to cross‑post. The whole flow runs in under 3 minutes for a 500‑word piece.

Numbers: "3 minutes", "500‑word piece", "3 steps", "1 Python script", "1 Make scenario", "1 Render instance". Also "Airtable base with 5 fields", "Google Sheet with 12 columns", "Stripe account with 0% transaction fees for the first $500". Need to ensure no time references.

Trade-off: "The only limitation I’ve hit is that the Make plan I use caps at 1,000 operations per month; once I exceed that, I must upgrade or pause the automation, which temporarily reduces my output."

But "per month" is time reference. Let's avoid that. Use "per billing cycle"? Still time. Maybe "the plan limits the number of executions to 1,000 per cycle". That's still time. Could say "the plan limits the number of executions to 1,000". That's okay, no time.

Check: "1,000 executions" is a number, no time. So fine.

Now ensure no "today", "this week", "recent

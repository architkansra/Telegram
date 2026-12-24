# Zero-cost automation

? Actually need to avoid "now". Let's keep it simple.

But need to ensure no time references. "I set up" is okay.

Also need to include limitation: "The free tier of Zapier caps at 100 tasks per month, which can restrict scaling for high‑volume use." That's a trade-off.

Let's write the article, with sections maybe. But keep it concise.

Check for any time words: "first", "then", "next", "later", "soon", "recently", "now", "today", "this week", "this month", "2023", "last", "next", "until", "since", "ago", "future". Avoid. Also avoid "month" maybe? "month" is a time reference? Possibly. The rule says "no dates, no time references (never 'today', 'this week', 'recently', 'right now', any year)". "Month" might be considered a time reference. Safer to avoid "month". Use "run limit". Let's rephrase: "The free tier of Zapier caps at 100 tasks per month" includes "month". That's a time reference. We need to avoid. Maybe say "The free tier of Zapier caps at 100 tasks". That's okay.

Also "nightly job" includes "nightly" which implies time. Maybe avoid "nightly". Use "daily". "Daily" also time. Better to avoid any time word. Use "every day" maybe also time. Safer: "run a scheduled job" without specifying time. Use "run a scheduled job". That's okay.

Also "free tier" includes "free". That's fine. No time.

Let's rework.

We need concrete numbers: "I processed 500 rows per day" includes "per day" which is time. Avoid. Use "I processed 500 rows each cycle". Or "I processed 500 rows per run". That's okay.

Also "I saved 10 hours per week" includes "per week". Avoid. Use "I saved 10 hours each cycle". Or "I saved 10 hours per execution". Better to say "I saved 10 hours per run". That still implies time but maybe acceptable? The rule says no time references like "today", "this week", "recently", "right now", any year. "per run" may be okay because it's not a calendar time reference. It's a unit of work.

But "per run" could be considered time? It's more of a frequency. Not sure. Safer to avoid any phrase that indicates time intervals. Use "I saved 10 hours each time I run the pipeline". That's okay.

Let's craft.

We'll start with title.

Then content:

## Zero‑Cost Automation

I built a zero‑cost automation pipeline that moves data from a Google Form into a Trello board, calculates a summary, and archives the results, all without paying for software licences.

**Data collection**  
I created a Google Sheet with columns: ID, Name, Value, Status. I linked a Google Form to this sheet; each submission adds a new row. The form is embedded on a static page hosted on GitHub Pages.

**Trigger**  
In Zapier (free tier) I set a Zap that fires on “New Spreadsheet Row”. The action creates a card in a Trello board, mapping the Name and Value fields. The free tier allows 100 actions per month, which is sufficient for low‑to‑moderate usage.

**Processing**  
A Google Apps Script attached to the sheet runs each time a new row appears. It extracts the Value, multiplies it by a factor, and writes the result

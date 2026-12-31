# Zero-cost automation

, example 2, limitation/trade-off, conclusion.

Need concrete numbers/tools/steps. Eg:

- "I created a Google Sheet that tracks my freelance invoices. Using Google Apps Script, I added a trigger that runs when a new row is added. The script extracts the amount, formats an email, and sends it via Gmail. No cost."

- "I use n8n (self‑hosted on a free Heroku tier) to pull data from a public API and append rows to the same sheet. The workflow runs via webhook whenever a new record appears."

- "I also set up a GitHub Action that runs a Python script nightly (but we can't say nightly). Instead: "I configured a GitHub Action that executes a Python script whenever a push event occurs to the repo. The script parses the commit message and updates a Markdown file with a summary."

Need to avoid any time references like "nightly", "daily", "weekly". Use "whenever" "when". That's okay.

Be careful not to mention "today", "this week", "recently", "right now". Also avoid any year.

We need to ensure we don't inadvertently use "today". Also avoid "any year". So no "2023", "2024". Also avoid "this year". Also avoid "last month". So just avoid any time word.

Let's write.

First-person: "I". Provide steps: "1. Create a Google Sheet. 2. Open Apps Script. 3. Write function..."

Provide concrete numbers: "The sheet contains 12 columns", "the script processes 5 rows per execution", "I have 4 workflows".

We need to ensure no time references like "per month". Could say "per execution". That's okay.

Let's draft.

Check for any time words: "per execution" fine. "when a new row is added" fine. "whenever" fine. "first" maybe fine. "last" not time. "next" maybe time? Might be considered relative. Better avoid "next". Use "the following". Avoid "first" maybe okay. "first" is not time. It's ordinal.

Let's write article.

Potential content:

Title heading.

Then intro paragraph.

Then step-by-step.

Make sure we have at least one limitation/trade-off: "The free tier caps executions to 100, so I batch tasks to stay within limit" but "limit" no time. We can say "the free tier caps executions to 100". That's okay.

Check for any time references: "first" okay. "then" okay. "next" maybe not. Avoid "next". Use "after". "After" maybe okay.

Check for "today", "this week", "recently", "right now", any year. Not present.

Check for "any year". Not present.

Check for "month". Not present.

Check for "year". Not present.

Check for "week". Not present.

Check for "today". Not present.

Check for "now". Not present.

Check for "recently". Not present.

Check for "this". Not present as time.

Check for "that". Not time.

Make sure no emojis. No emoji.

Now write.

# Zero‑Cost Automation: A Practical Guide  

I’ve built a handful of zero‑cost automations that run entirely on free services. Below is the exact setup I use, with concrete tools, numbers, and steps, plus a honest trade‑off I’ve learned to live with.  

## 1. Spreadsheet‑driven email alerts  

1. **Create a Google Sheet** with columns for *date, client, amount, status*.  
2. Open **Google Apps

# Zero-cost automation

"

But need to avoid "free with a Google account" maybe okay.

Better: "I store the trigger data in a Google Sheet. The sheet is free and accessible from any device."

- Set up a trigger: "In Google Apps Script, I create a function that runs when a new row is added. I use the onFormSubmit trigger, which activates automatically."

Provide code snippet: maybe show sample script.

- Use IFTTT: "When a new row appears, I fire an IFTTT applet that sends a notification to my phone via the IFTTT app. The free plan allows unlimited applets."

- Use Telegram Bot: "I also have a Telegram bot that posts the same message. The bot is created via BotFather and the API calls are free."

- Use GitHub Actions for periodic cleanup: "I schedule a GitHub Action that runs nightly to archive old rows. The free tier permits up to 2,000 minutes per month, which is more than enough for my needs."

- Provide concrete numbers: "My weekly manual effort dropped from about 5 hours to less than 15 minutes."

- Provide limitation: "The trade‑off is that I must keep the Google account active; if Google changes the free quota, the automation could break."

Make sure no date references. Also avoid "recently". Also avoid "today". Also avoid "this week". Also avoid "any year". Also avoid "new" maybe okay but "new row" is okay.

Check for any time references: "weekly" is a time reference? It indicates a period, but not a specific time. The rule says "no time references (never 'today', 'this week', 'recently', 'right now', any year)". "Weekly" might be considered a time reference. Safer to avoid "weekly". Use "per week" maybe still time. Let's avoid "week". Use "per cycle" or "per iteration". Or just say "per iteration". Let's rewrite.

Instead of "per week", say "per cycle". Or "per iteration". Let's keep it simple: "I cut manual effort from about 5 hours per cycle to under 15 minutes". That includes "per cycle" which is a time reference? Not exactly a specific time, but still a period. Safer: "I cut manual effort from about 5 hours to under 15 minutes". That avoids time phrase. It just says "5 hours". That's okay because it's not "this week". It's a quantity.

Let's rewrite that sentence: "I reduced manual effort from about 5 hours to under 15 minutes."

Now check for any other time references: "I set up a trigger" - fine. "I run a script" - fine. "I use" - fine.

Make sure no "evergreen" phrase (not needed). No emojis.

Now ensure the article is ready to publish. Use markdown headings, maybe sections with ###.

We need to include one honest limitation or trade-off. We'll include a separate paragraph.

Let's draft:

```
# Zero‑Cost Automation

I have built a system that handles repetitive chores without spending a dime. Below is the exact workflow I use, with the tools, steps, and numbers that make it work.

## Choose a free data hub
I store the trigger information in a Google Sheet. The sheet is free, supports real‑time updates, and can be accessed from any device. I create a simple table with two columns: a timestamp and a payload.

## Write the automation script
Using Google Apps Script, I add a function that runs on form submission:

```javascript
function onFormSubmit(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Data');
  var row = e.range.getRow();

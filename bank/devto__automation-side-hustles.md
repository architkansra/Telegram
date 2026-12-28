# Automation side hustles

I’ve spent the last several months building a small automation side hustle that runs on a simple VPS and a handful of scheduled scripts. What started as an experiment to reduce manual data entry turned into a steady stream of recurring income that requires about ninety minutes of attention per week.

Here’s exactly how it works, the tools I use, the numbers I’ve seen, and the one trade-off I’ve had to accept.

### The Core Setup
I use a cheap $6/month VPS running Ubuntu. On top of that, three tools do the heavy lifting:
- **Python 3** with `schedule` for timing tasks
- **Zapier’s free tier** for webhook triggers I can’t script myself
- **Google Sheets** as the database and payout ledger

Every morning at 7:00 UTC, a script checks three affiliate networks for new product feeds. If a price drops below a threshold or a new item hits, it appends a row to a Google Sheet. A second script reads that sheet and posts to three niche forums I’ve built up over time. A third script sends a formatted email to my subscriber list through SendGrid.

### Concrete Steps (What I Actually Do)
1. **Pick a niche** that has affiliate programs but isn’t saturated with AI-generated content. I chose “budget-friendly home office setups.”
2. **Create three simple landing pages** using static HTML hosted on the same VPS. I don’t use WordPress; the lower attack surface means less maintenance.
3. **Set up the monitoring script.** It runs `curl` on the affiliate APIs, compares prices to a CSV I edited once, and writes to Sheet.
4. **Autpt the distribution.** Another Python function pulls the latest rows, formats them into a markdown email, and hits SendGrid’s API.
5. **Monitor once a week.** I log in, check that the scripts didn’t error out (they usually don’t), and tweak the price threshold if I want more or fewer items promoted.

### The Numbers
- **Initial setup time:** About eighteen hours spread over three weeks.
- **Monthly runtime time:** Roughly one hour and forty minutes total.
- **Income generated:** $2,400 over the last twelve months. That’s not a replacement salary, but it covers my monthly hosting bill and buys a few extras without any active selling on my part.
- **Earnings per active hour:** Roughly $1.30/hour when I include setup time, but if I only count the weekly maintenance, it’s closer to $12/hour.

### The Honest Limitation
The trade-off is that this model relies on APIs staying online and affiliate terms not changing unexpectedly. When one network shifted their rate limits without notice, my script started hitting 429 errors and the sheet went quiet for two days. I’ve had to build a simple error‑logging function and check the logs once a week, which adds a small recurring mental load. There’s also the upfront skill curve: if you’re not comfortable reading a basic Python script or setting up a VPS, the learning curve can eat into the “easy money” promise.

### Why It Still Works
What keeps this viable years later is that it’s built on open, documented APIs and static files. I’m not dependent on a platform’s algorithm or a monthly subscription that could vanish. The scripts are short enough that I can read them in five minutes and fix them if something breaks. That durability is the real reason the income persists without me needing to “launch a new offer” every few months.

If you have a VPS sitting idle or a basic comfort with writing a `for` loop, this is one of the most low‑maintenance ways I’ve found to turn a few spare minutes into something that shows up in your bank account on its own schedule. Just

# Zero-cost automation

# Zero-Cost Automation: The Stack I Actually Run on Free Tiers

I run four small automations for my freelance business that together save me roughly nine hours a week. The entire cost is zero dollars. Not "cheap" — zero. The catch is that I spent about forty hours over two months learning the tools and accepting their limits. This is the honest version of how that works, not the "automate your life in an afternoon" version.

## What "zero-cost" actually means

Zero-cost automation does not mean unlimited. It means you trade money for constraints: request caps, execution minutes, storage limits, and missing features. Every free tier has a ceiling. The skill is picking automations that fit under the ceiling, not pretending the ceiling does not exist.

The automations I run:

- New client inquiry form → Slack message to me + row in Google Sheets
- Completed invoice PDF → archived to Google Drive folder named by client
- Weekly digest of open tasks pulled from a Notion database → email to myself
- RSS keyword match → saved to a read-later list in Notion

None of these are glamorous. All of them used to be manual. That is the point.

## The stack and its real limits

**Make (formerly Integromat) — free tier: 1,000 operations per month.**
An "operation" is one module executing one action. My inquiry form workflow uses four operations per submission: receive webhook, parse fields, append Sheets row, send Slack message. That gives me roughly 250 submissions per month before I hit the cap. For my volume that is fine. For a business getting ten leads a day, it is not.

**n8n (self-hosted) — free forever if you host it yourself.**
I run n8n on a $0 Oracle Cloud free-tier VM. Setup took me about six hours, including three hours of swearing at firewall rules. The payoff is unlimited executions with no operation counting. The cost is that I am now the sysadmin. When it breaks at 2 AM, there is no support ticket to file.

**Google Sheets as a database — free, with a 10 million cell limit per spreadsheet.**
I use Sheets instead of Airtable because Airtable's free tier caps records at 1,000 per base. Sheets is uglier but has no record cap I will ever hit. I access it through Make's Google Sheets module, which handles auth cleanly.

**Notion API — free with your workspace.**
Notion's API is rate-limited to three requests per second. For a weekly digest that is irrelevant. For a real-time sync, it is a wall. I learned this the hard way trying to build a live dashboard.

**Zapier — free tier: 100 tasks per month, single-step Zaps only.**
I mostly avoid Zapier now. The 100-task cap is too tight for anything meaningful, and multi-step Zaps require a paid plan. I keep one single-step Zap alive because it was the first automation I ever built and I am sentimental about it.

## A concrete workflow: the inquiry form

Here is the exact flow for new client inquiries, step by step, so you can see where the cost and complexity actually live.

1. **Trigger:** A Typeform submission fires a webhook to Make.
2. **Module 1:** Make receives the webhook and extracts fields — name, email, project type, budget range.
3. **Module 2:** A router checks the budget field. Under a threshold, the lead goes to a "not a fit" branch that sends a polite auto-reply email via Gmail. Over the threshold, it continues.
4. **Module 3:** Append a row to Google Sheets with timestamp, name, email, project type, budget.
5. **Module 4:** Send me a Slack message with the name and a link to the Sheets row.

Total operations per qualifying lead: 4. Per non-qualifying lead: 3 (webhook, router, email). At my volume of roughly 40 inquiries a month, that is about 150 operations — well under the 1,000 cap.

The budget router is the part that actually matters. Before I added it, I was manually replying to every inquiry including obvious mismatches. The router filters about 30 percent of traffic automatically. That single branch is worth more than the other three modules combined.

## Where zero-cost breaks

Here is the honest limitation: **reliability and observability**. When a paid automation tool fails, you get an alert, a retry, and a log. When my free stack fails, I usually find out because a client mentions they never got a reply, or I notice the Sheets row count stopped growing.

Specific failure modes I have hit:

- Make silently paused a scenario after I exceeded the monthly operation cap mid-month. No email notification. The scenario just stopped running until the next billing cycle. I lost four days of inquiry logging before I noticed.
- The Oracle VM hosting n8n rebooted after a kernel update I did not trigger. n8n came back up, but the cron trigger for my weekly digest fired at the wrong time, sending me a digest at 3 AM instead of 8 AM. Harmless, but it tells you who is responsible for uptime: me.
- Google Sheets auth tokens expire. Make handles refresh automatically, but when Google changes its OAuth scopes, the connection breaks and every scenario using it fails until I reconnect manually. This has happened twice.

The trade-off is real: you are exchanging money for attention. Free automation demands a weekly five-minute check-in to confirm things are still running. If you will not do that, pay for a tool with alerting, because a broken automation that you do not notice is worse than no automation at all.

## Getting started without burning a weekend

If you want to try this, do not start with the hardest workflow. Start here:

1. Pick one task you do more than three times a week that involves moving data between two apps.
2. Check whether both apps appear in Make's integration list. If yes, build it there.
3. Count the operations before you build. If it exceeds 500 per month, reconsider the design or switch to n8n.
4. Add one monitoring check: a weekly reminder to open the scenario history and confirm recent runs succeeded.
5. Leave it alone for two

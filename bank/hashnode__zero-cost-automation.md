# Zero-cost automation

# How I Automate Repetitive Work for $0: A Practitioner's Stack

I automate roughly 12 hours of weekly admin work without paying for a single automation subscription. The trick is not finding one magical free tool; it is chaining several free tiers so each one stays under its own limit.

Here is the stack I actually run, the numbers behind it, and where it breaks.

## The constraint that shaped everything

Every paid automation platform charges per "task" or "operation." At low volume that is cheap; at moderate volume it becomes the largest line item in a solo business. I set a hard rule: no recurring automation spend until a process has run manually for 30 days and proven it is worth automating. That filter alone killed half my ideas.

## The free stack I use

| Layer | Tool | Free limit I design around |
|---|---|---|
| Trigger/schedule | GitHub Actions | 2,000 minutes/month |
| Logic/workflow | n8n self-hosted on Oracle Cloud Always Free | Unlimited runs, 1 OCPU / 1 GB RAM |
| Spreadsheet as database | Google Sheets + Apps Script | 6 min execution, 20,000 URL fetch calls/day |
| Lightweight glue | Make.com free tier | 1,000 operations/month |
| Notifications | Telegram Bot API | Free, no stated cap for normal use |
| Email parsing | Gmail filters + Apps Script | Included with account |

One important detail: I do **not** run n8n on a laptop. A laptop sleeps, and a sleeping machine breaks cron jobs silently. The Oracle Always Free tier VM runs 24/7 and has stayed up through two years of use.

## A concrete example: lead capture to CRM

A prospect fills a Typeform. I want the row in Sheets, a Slack-style ping to Telegram, and a follow-up email queued.

1. Typeform webhook fires to a public n8n webhook URL.
2. n8n checks a Google Sheet for duplicate email (Apps Script endpoint, ~200 ms).
3. If new, append the row via the Sheets node.
4. Send a Telegram message with name, company, and a deep link to the row.
5. Add the contact to a "follow-up" label in Gmail via a separate Apps Script triggered by a queued sheet row.

Total latency: about 1.2 seconds end to end. Cost: $0. The one paid piece in this chain is Typeform itself, but the free plan handles 10 responses/month, which covers testing and low-volume launches.

## Where free stacks actually hurt

- **Debugging is slower.** Free tiers rarely give you execution history beyond 7-30 days. When a workflow fails on a Saturday, you are reading raw logs, not a friendly replay UI.
- **Rate limits bite in batches.** Google Sheets allows ~60 writes/minute per user. I once queued 400 rows from a CSV import and hit a 429. Fix: chunk into batches of 50 with a 2-second sleep between chunks.
- **Cold starts.** A free VM with 1 GB RAM can take 8-12 seconds to respond after idle. For webhook-driven flows, that is fine; for user-facing latency, it is not.
- **Maintenance tax.** Every free tool changes its UI and limits. I budget roughly 2 hours/month just to keep the stack alive.

## The honest trade-off

Free automation trades money for attention. The system works well under ~5,000 events/month. Above that, the time I spend babysitting limits, chasing 429 errors, and reading changelogs exceeds the cost of a $29/month paid tier. The cutover point in my experience is not a dollar figure; it is the first month I lose a lead because a free limit silently dropped a workflow.

## Starter checklist

If I were rebuilding from zero:

1. Pick one repetitive task with a clear input and output.
2. Build it in n8n with a manual trigger first, no webhooks.
3. Add the webhook only after 10 successful manual runs.
4. Log every run to a sheet with timestamp and status.
5. Set a Telegram alert on any non-200 response.
6. Revisit the flow after 30 days; cut it or keep it.

The discipline matters more than the tooling. Free tiers are generous enough that most solo operators never need to pay for automation at all — provided they treat the free limits as design constraints rather than obstacles.

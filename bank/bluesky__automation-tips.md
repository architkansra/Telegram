# Automation tips

# The Automation Rule I Wish I'd Learned Sooner

I've automated 30+ workflows, and the single rule that saved me the most hours: never automate a task I haven't done manually at least 20 times.

Manual repetition exposes the edge cases first — the invoice with a missing tax ID, the customer who emails in ALL CAPS, the CSV with a trailing comma. Bots choke on those. Humans barely notice them.

My stack: **n8n** for self-hosted logic, **Zapier** for quick SaaS glue, and a cron job on a $5 VPS for anything needing shell access. Every flow logs the input payload to a SQLite table so I can replay the exact input when something breaks.

Three rules I follow:

1. **Idempotency first.** Every action checks "did I already do this?" before running again. Prevents duplicate charges and double emails.
2. **Fail loud, not silent.** A Slack ping on error. Silent failures cost days to discover.
3. **Human gate for money.** Any flow touching payments pauses for a manual approve click. Worth the friction.

Honest trade-off: automation debt. I spend roughly 3 hours a month maintaining flows that save me about 12. Net positive — but only because I budget that maintenance. Skip it and the whole thing rots.

If you're starting: pick ONE painful repetitive task, time it for a week, automate only that, measure, then pick the next.
